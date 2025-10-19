import threading
import time
from queue import PriorityQueue
from task import Task, Priority

class TaskScheduler:
    def __init__(self, num_workers=4):
        self.task_queue = PriorityQueue()
        self.num_workers = num_workers
        self.workers = []
        self.results = []
        self.lock = threading.Lock()
        self.running = False
    
    def add_task(self, task: Task):
        """Adiciona tarefa à fila com base na prioridade"""
        # Quanto menor o valor da prioridade, maior a precedência
        priority_value = task.priority.value
        self.task_queue.put((priority_value, task.id, task))
    
    def worker(self, worker_id):
        """Função executada por cada worker"""
        while self.running or not self.task_queue.empty():
            try:
                # Timeout para verificar se ainda está rodando
                priority, task_id, task = self.task_queue.get(timeout=1)
                
                print(f"Worker {worker_id} → {task.priority.name}")
                start_time = time.time()
                result = task.process()
                end_time = time.time()
                
                with self.lock:
                    self.results.append({
                        'task_id': task.id,
                        'priority': task.priority.name,
                        'result': result,
                        'worker': worker_id,
                        'processing_time': end_time - start_time
                    })
                
                self.task_queue.task_done()
                
            except:
                continue
    
    def process_sequential(self, tasks):
        """Processa tarefas sequencialmente"""
        print("=== PROCESSAMENTO SEQUENCIAL ===")
        start_time = time.time()
        sequential_results = []
        
        for task in sorted(tasks, key=lambda x: x.priority.value):
            result = task.process()
            sequential_results.append(result)
        
        total_time = time.time() - start_time
        print(f"Tempo total sequencial: {total_time:.2f}s")
        return total_time, sequential_results
    
    def process_parallel(self, tasks):
        """Processa tarefas em paralelo"""
        print("\n=== PROCESSAMENTO PARALELO ===")
        
        # Adiciona todas as tarefas na fila
        for task in tasks:
            self.add_task(task)
        
        # Inicia os workers
        self.running = True
        self.results = []
        self.workers = []
        
        start_time = time.time()
        
        for i in range(self.num_workers):
            worker_thread = threading.Thread(target=self.worker, args=(i+1,))
            worker_thread.daemon = True
            worker_thread.start()
            self.workers.append(worker_thread)
        
        # Aguarda todas as tarefas serem processadas
        self.task_queue.join()
        
        # Para os workers
        self.running = False
        
        total_time = time.time() - start_time
        print(f"Tempo total paralelo: {total_time:.2f}s")
        
        # Aguarda threads terminarem
        for worker in self.workers:
            worker.join(timeout=2)
        
        return total_time, self.results
    
    def generate_report(self, seq_time, par_time, parallel_results):
        """Gera relatório comparativo"""
        print("\n" + "="*50)
        print("RELATÓRIO DE PROCESSAMENTO")
        print("="*50)
        
        print(f"\nTempo Sequencial: {seq_time:.2f}s")
        print(f"Tempo Paralelo: {par_time:.2f}s")
        print(f"Speedup: {seq_time/par_time:.2f}x")
        print(f"Eficiência: {(seq_time/par_time)/self.num_workers*100:.1f}%")
        
        print(f"\nDistribuição por Prioridade:")
        priority_count = {}
        for result in parallel_results:
            priority = result['priority']
            priority_count[priority] = priority_count.get(priority, 0) + 1
        
        for priority, count in priority_count.items():
            print(f"  {priority}: {count} tarefas")
        
        print(f"\nDistribuição por Worker:")
        worker_count = {}
        for result in parallel_results:
            worker = result['worker']
            worker_count[worker] = worker_count.get(worker, 0) + 1
        
        for worker, count in worker_count.items():
            print(f"  Worker {worker}: {count} tarefas")