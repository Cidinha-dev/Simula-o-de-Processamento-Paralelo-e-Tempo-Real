# Simulação de Processamento Paralelo e Tempo Real

## 📖 Descrição
Sistema que simula processamento paralelo de tarefas com diferentes níveis de prioridade, demonstrando os benefícios do paralelismo frente ao processamento sequencial.

## 🚀 Como Executar

### Pré-requisitos
- Python 3.6 ou superior

### Execução
```bash
# Clone ou descompacte o projeto
cd processamento_paralelo

# Execute o programa principal
python main.py



## 🎯 Características da Implementação

### 1. **Sistema de Prioridades**
- **CRITICAL**: Tarefas de monitoramento (processamento rápido)
- **HIGH**: Tarefas importantes
- **MEDIUM**: Tarefas regulares  
- **LOW**: Tarefas em background

### 2. **Mecanismo de Escalonamento**
- Fila prioritária baseada em valores numéricos
- Múltiplos workers processando concorrentemente
- Bloqueio thread-safe para recursos compartilhados

### 3. **Métricas e Comparação**
- Tempo total de execução
- Speedup (ganho de performance)
- Eficiência do paralelismo
- Distribuição por worker e prioridade

## 📦 Para Entregar

Compacte os 4 arquivos em um ZIP:
```bash
processamento_paralelo.zip
├── main.py
├── task_scheduler.py
├── task.py
└── README.md


🚀 SIMULAÇÃO DE PROCESSAMENTO PARALELO E TEMPO REAL
=======================================================
Total de tarefas geradas: 16
Distribuição de prioridades:
  CRITICAL: 3 tarefas
  HIGH: 5 tarefas
  MEDIUM: 5 tarefas
  LOW: 3 tarefas

=== PROCESSAMENTO SEQUENCIAL ===
Processando tarefa 1 [CRITICAL] - Tempo: 0.15s
✓ Concluída: Tarefa 1 processada - Prioridade: CRITICAL
...
Tempo total sequencial: 8.45s

=== PROCESSAMENTO PARALELO ===
Worker 1 → CRITICAL
Worker 2 → CRITICAL
Worker 3 → CRITICAL
Worker 4 → HIGH
...
Tempo total paralelo: 2.89s

==================================================
RELATÓRIO DE PROCESSAMENTO
==================================================

Tempo Sequencial: 8.45s
Tempo Paralelo: 2.89s
Speedup: 2.92x
Eficiência: 73.0%