import random
from task import Task, Priority
from task_scheduler import TaskScheduler

def generate_tasks(num_tasks=20):
    """Gera lista de tarefas com diferentes prioridades"""
    tasks = []
    priorities = [Priority.CRITICAL, Priority.HIGH, Priority.MEDIUM, Priority.LOW]
    
    for i in range(num_tasks):
        # Distribuição de prioridades (mais tarefas críticas)
        if i < num_tasks * 0.2:  # 20% críticas
            priority = Priority.CRITICAL
        elif i < num_tasks * 0.5:  # 30% altas
            priority = Priority.HIGH
        elif i < num_tasks * 0.8:  # 30% médias
            priority = Priority.MEDIUM
        else:  # 20% baixas
            priority = Priority.LOW
        
        # Tempo de processamento varia com a prioridade
        if priority == Priority.CRITICAL:
            processing_time = random.uniform(0.1, 0.3)
        elif priority == Priority.HIGH:
            processing_time = random.uniform(0.2, 0.5)
        elif priority == Priority.MEDIUM:
            processing_time = random.uniform(0.3, 0.8)
        else:
            processing_time = random.uniform(0.5, 1.2)
        
        task = Task(
            id=i+1,
            priority=priority,
            data=f"Dados da tarefa {i+1}",
            processing_time=processing_time
        )
        tasks.append(task)
    
    return tasks

def main():
    print("🚀 SIMULAÇÃO DE PROCESSAMENTO PARALELO E TEMPO REAL")
    print("=" * 55)
    
    # Gera tarefas
    tasks = generate_tasks(16)
    
    print(f"Total de tarefas geradas: {len(tasks)}")
    print("Distribuição de prioridades:")
    for priority in Priority:
        count = sum(1 for task in tasks if task.priority == priority)
        print(f"  {priority.name}: {count} tarefas")
    
    # Cria scheduler
    scheduler = TaskScheduler(num_workers=4)
    
    # Processamento sequencial
    seq_time, seq_results = scheduler.process_sequential(tasks.copy())
    
    # Processamento paralelo
    par_time, par_results = scheduler.process_parallel(tasks.copy())
    
    # Gera relatório
    scheduler.generate_report(seq_time, par_time, par_results)

if __name__ == "__main__":
    main()