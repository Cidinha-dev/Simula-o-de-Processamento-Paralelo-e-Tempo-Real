import time
import random
from enum import Enum
from dataclasses import dataclass

class Priority(Enum):
    CRITICAL = 0
    HIGH = 1
    MEDIUM = 2
    LOW = 3

@dataclass
class Task:
    id: int
    priority: Priority
    data: any
    processing_time: float
    
    def process(self):
        """Simula o processamento da tarefa"""
        print(f"Processando tarefa {self.id} [{self.priority.name}] - Tempo: {self.processing_time:.2f}s")
        time.sleep(self.processing_time)
        result = f"Tarefa {self.id} processada - Prioridade: {self.priority.name}"
        print(f"✓ Concluída: {result}")
        return result