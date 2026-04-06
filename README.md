# Python FastAPI AI - Monorepo

Este repositório tem dois projetos separados:

- `orchestrator/` -> API FastAPI (orquestrador)
- `chat/` -> UI Streamlit (chat)

## Projeto 1: Orchestrator

Entrar na pasta e instalar:

```bash
cd orchestrator
pip install -r requirements.txt
```

Executar:

```bash
python run.py
```

Porta padrão: `3001`.

## Projeto 2: Chat

Entrar na pasta e instalar:

```bash
cd chat
pip install -r requirements.txt
```

Executar:

```bash
python run.py
```

Porta padrão: `8501`.

## Observação

Os dois projetos usam Ollama em `http://localhost:11434`, modelo `phi3:mini`.
