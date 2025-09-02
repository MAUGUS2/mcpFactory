# 🛠️ Desenvolvendo Seu Próprio MCP

> **Tutorial prático** para criar seu próprio servidor MCP usando o MCP Factory como base

## 🎯 O que vamos construir

```mermaid
graph LR
    A[💡 Ideia] --> B[📋 Planejar Tools]
    B --> C[🔨 Copiar Template]
    C --> D[✏️ Adaptar Código]
    D --> E[🧪 Testar]
    E --> F[🚀 MCP Pronto!]
    
    style A fill:#e3f2fd
    style D fill:#fff3e0
    style F fill:#e8f5e8
```

**Exemplo prático:** Vamos criar um **Task Manager MCP** - gerenciador de tarefas interativo

---

## 📋 Passo 1: Planeje suas Tools

### 🤔 **Perguntas essenciais:**

```mermaid
mindmap
  root((Seu MCP))
    O que faz?
      Problema resolve
      Usuários alvo
      Diferencial
    Quais tools?
      Criar
      Listar
      Atualizar
      Deletar
      Consultar
    Two-way?
      Precisa perguntar?
      Múltiplos usuários?
      Mantém estado?
```

### 📝 **Exemplo: Task Manager MCP**

**O que faz:** Gerencia tarefas com prioridades e deadlines

**Tools planejadas:**
1. `create_task` - Cria nova tarefa
2. `list_tasks` - Lista todas as tarefas
3. `update_task` - Atualiza status
4. `ask_task_details` - **Two-way!** Pergunta detalhes
5. `get_suggestions` - Sugere próximas tarefas

---

## 🔨 Passo 2: Copie o Template Base

### 📂 **Crie a estrutura:**

```bash
# 1. Crie diretório para seu MCP
mkdir -p ~/Projects/mcpFactory/src/servers/task_manager/fastmcp
cd ~/Projects/mcpFactory/src/servers/task_manager/fastmcp

# 2. Copie o template base
cp ../../two_way/fastmcp/server_two_way.py server_task_manager.py

# 3. Crie cliente de teste (opcional)
mkdir -p ~/Projects/mcpFactory/src/clients/task_manager/fastmcp
cp ~/Projects/mcpFactory/src/clients/two_way/fastmcp/client_two_way.py \
   ~/Projects/mcpFactory/src/clients/task_manager/fastmcp/client_task_manager.py
```

---

## ✏️ Passo 3: Adapte o Código

### 🎯 **Template inicial adaptado:**

```python
#!/usr/bin/env python3
"""
📋 Task Manager MCP Server
Gerenciador de tarefas interativo com two-way communication
"""

from fastmcp import FastMCP
from datetime import datetime, timedelta
from typing import Dict, List, Optional

# 1️⃣ Crie seu servidor com nome descritivo
server = FastMCP("Task Manager MCP - Interactive Todo System")

# 2️⃣ Estado global (sessões para múltiplos usuários)
user_tasks: Dict[str, List[dict]] = {}

# 3️⃣ Implemente suas tools

@server.tool()
async def create_task(
    user_id: str,
    title: str,
    priority: str = "medium"
) -> str:
    """
    Cria uma nova tarefa para o usuário
    
    Args:
        user_id: Identificador único do usuário
        title: Título da tarefa
        priority: low, medium, high (padrão: medium)
    """
    # Inicializa lista se não existir
    if user_id not in user_tasks:
        user_tasks[user_id] = []
    
    # Cria a tarefa
    task = {
        "id": f"TASK-{len(user_tasks[user_id])+1:03d}",
        "title": title,
        "priority": priority,
        "status": "pending",
        "created_at": datetime.now().isoformat(),
        "deadline": None
    }
    
    user_tasks[user_id].append(task)
    
    # 🔄 TWO-WAY: Pergunta sobre deadline
    return f"""✅ Tarefa '{title}' criada com ID {task['id']}!

❓ Gostaria de adicionar um deadline para esta tarefa?
   Responda com a data (ex: 2024-12-31) ou 'não'."""

@server.tool()
async def set_deadline(
    user_id: str,
    task_id: str,
    deadline: str
) -> str:
    """Define deadline para uma tarefa"""
    if user_id not in user_tasks:
        return "❌ Usuário sem tarefas"
    
    for task in user_tasks[user_id]:
        if task["id"] == task_id:
            if deadline.lower() != "não":
                task["deadline"] = deadline
                return f"📅 Deadline definido para {deadline}"
            else:
                return "✅ Tarefa criada sem deadline"
    
    return "❌ Tarefa não encontrada"

@server.tool()
async def list_tasks(
    user_id: str,
    status: Optional[str] = None
) -> dict:
    """Lista tarefas do usuário com filtros opcionais"""
    if user_id not in user_tasks:
        return {
            "tasks": [],
            "message": "Você ainda não tem tarefas. Crie sua primeira!"
        }
    
    tasks = user_tasks[user_id]
    
    # Filtrar por status se especificado
    if status:
        tasks = [t for t in tasks if t["status"] == status]
    
    # Ordenar por prioridade
    priority_order = {"high": 0, "medium": 1, "low": 2}
    tasks.sort(key=lambda x: priority_order.get(x["priority"], 3))
    
    return {
        "total": len(tasks),
        "tasks": tasks,
        "summary": {
            "pending": len([t for t in user_tasks[user_id] if t["status"] == "pending"]),
            "in_progress": len([t for t in user_tasks[user_id] if t["status"] == "in_progress"]),
            "done": len([t for t in user_tasks[user_id] if t["status"] == "done"])
        }
    }

@server.tool()
async def update_task_status(
    user_id: str,
    task_id: str,
    new_status: str
) -> str:
    """
    Atualiza o status de uma tarefa
    
    Status válidos: pending, in_progress, done, cancelled
    """
    valid_statuses = ["pending", "in_progress", "done", "cancelled"]
    
    if new_status not in valid_statuses:
        return f"❌ Status inválido. Use: {', '.join(valid_statuses)}"
    
    if user_id not in user_tasks:
        return "❌ Usuário sem tarefas"
    
    for task in user_tasks[user_id]:
        if task["id"] == task_id:
            old_status = task["status"]
            task["status"] = new_status
            task["updated_at"] = datetime.now().isoformat()
            
            # 🔄 TWO-WAY: Pergunta sobre próxima ação
            if new_status == "done":
                pending = [t for t in user_tasks[user_id] if t["status"] == "pending"]
                if pending:
                    next_task = pending[0]
                    return f"""✅ Tarefa {task_id} concluída!

🎯 Próxima sugestão: '{next_task['title']}' (Prioridade: {next_task['priority']})
❓ Deseja começar esta tarefa agora? (sim/não)"""
            
            return f"✅ Status atualizado: {old_status} → {new_status}"
    
    return "❌ Tarefa não encontrada"

@server.tool()
async def get_productivity_insights(user_id: str) -> dict:
    """Analisa produtividade e sugere melhorias"""
    if user_id not in user_tasks:
        return {"message": "Crie algumas tarefas primeiro para ver insights!"}
    
    tasks = user_tasks[user_id]
    total = len(tasks)
    done = len([t for t in tasks if t["status"] == "done"])
    
    # Calcular métricas
    completion_rate = (done / total * 100) if total > 0 else 0
    high_priority_pending = len([
        t for t in tasks 
        if t["status"] == "pending" and t["priority"] == "high"
    ])
    
    # Gerar insights
    insights = []
    
    if completion_rate < 50:
        insights.append("💡 Tente quebrar tarefas grandes em menores")
    
    if high_priority_pending > 3:
        insights.append("⚠️ Você tem muitas tarefas de alta prioridade pendentes")
    
    if done > 10:
        insights.append("🌟 Ótimo progresso! Continue assim!")
    
    return {
        "metrics": {
            "total_tasks": total,
            "completed": done,
            "completion_rate": f"{completion_rate:.1f}%",
            "high_priority_pending": high_priority_pending
        },
        "insights": insights,
        "suggestion": "Foque nas tarefas de alta prioridade primeiro!"
    }

@server.tool()
async def clear_completed_tasks(user_id: str) -> str:
    """Remove tarefas concluídas (limpeza)"""
    if user_id not in user_tasks:
        return "❌ Nenhuma tarefa para limpar"
    
    before = len(user_tasks[user_id])
    user_tasks[user_id] = [
        t for t in user_tasks[user_id] 
        if t["status"] != "done"
    ]
    after = len(user_tasks[user_id])
    
    removed = before - after
    return f"🧹 {removed} tarefa(s) concluída(s) removida(s)"

# 4️⃣ Execute o servidor
if __name__ == "__main__":
    print("📋 Task Manager MCP Server iniciando...")
    print("🔄 Two-way communication habilitado")
    print("👥 Suporte a múltiplos usuários")
    
    # StreamableHTTP para two-way
    server.run(
        transport="streamable-http",
        port=8081  # Porta diferente para não conflitar
    )
```

---

## 🧪 Passo 4: Teste seu MCP

### 🚀 **Inicie o servidor:**

```bash
cd ~/Projects/mcpFactory/src/servers/task_manager/fastmcp
uv run python server_task_manager.py
```

### 🌐 **Teste com Inspector:**

⚠️ **Lembre-se: Use Chrome ou Firefox (Safari tem problemas de CORS)**

```bash
# Terminal separado
cd ~/Projects/mcpFactory
./scripts/start-inspector.sh
```

**Configuração:**
- Transport: `Streamable HTTP`
- URL: `http://127.0.0.1:8081/mcp/` (porta 8081!)

### 🎮 **Sequência de teste:**

```mermaid
sequenceDiagram
    participant U as 👤 Você
    participant I as 🌐 Inspector
    participant S as 📋 Task Manager
    
    U->>I: create_task("user1", "Estudar MCP")
    I->>S: Cria tarefa
    S->>I: "✅ Criada! Quer adicionar deadline?"
    I->>U: Mostra pergunta
    
    U->>I: set_deadline("user1", "TASK-001", "2024-12-31")
    I->>S: Define deadline
    S->>I: "📅 Deadline definido"
    
    U->>I: list_tasks("user1")
    I->>S: Lista tarefas
    S->>I: {tasks: [...], summary: {...}}
    
    U->>I: update_task_status("user1", "TASK-001", "done")
    I->>S: Marca como concluída
    S->>I: "✅ Concluída! Próxima: 'Revisar código'"
```

---

## 🎨 Passo 5: Personalize e Expanda

### 💡 **Ideias para melhorar:**

#### 1️⃣ **Adicione Persistência:**
```python
import json
from pathlib import Path

def save_tasks():
    """Salva tarefas em arquivo JSON"""
    Path("data").mkdir(exist_ok=True)
    with open("data/tasks.json", "w") as f:
        json.dump(user_tasks, f, indent=2)

def load_tasks():
    """Carrega tarefas do arquivo"""
    try:
        with open("data/tasks.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# No início do servidor
user_tasks = load_tasks()

# Após cada modificação
save_tasks()
```

#### 2️⃣ **Adicione Validações:**
```python
@server.tool()
async def create_task_validated(
    user_id: str,
    title: str,
    priority: str = "medium"
) -> str:
    # Validações
    if not user_id or not user_id.strip():
        return "❌ User ID é obrigatório"
    
    if not title or len(title) < 3:
        return "❌ Título deve ter pelo menos 3 caracteres"
    
    if priority not in ["low", "medium", "high"]:
        return "❌ Prioridade deve ser: low, medium ou high"
    
    # Continua com a criação...
```

#### 3️⃣ **Adicione Integração com APIs:**
```python
import httpx

@server.tool()
async def sync_with_github(user_id: str, repo: str) -> dict:
    """Sincroniza tarefas com GitHub Issues"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"https://api.github.com/repos/{repo}/issues"
        )
        issues = response.json()
        
        # Converter issues em tarefas
        for issue in issues:
            task = {
                "id": f"GH-{issue['number']}",
                "title": issue['title'],
                "priority": "high" if "bug" in issue["labels"] else "medium",
                "status": "pending" if issue["state"] == "open" else "done"
            }
            # Adicionar à lista do usuário...
```

---

## 📦 Passo 6: Prepare para Compartilhar

### 📝 **Crie documentação:**

```markdown
# Task Manager MCP

## O que faz
Gerenciador de tarefas interativo com suporte two-way

## Tools disponíveis
- `create_task` - Cria tarefa com prioridade
- `list_tasks` - Lista e filtra tarefas
- `update_task_status` - Atualiza status
- `get_productivity_insights` - Análise de produtividade

## Como usar
1. Instale: `uv add fastmcp`
2. Execute: `uv run python server_task_manager.py`
3. Conecte no Inspector (porta 8081)

## Exemplos
[Adicione exemplos de uso]
```

### 🧪 **Adicione testes:**

```python
# tests/test_task_manager.py

import pytest
from server_task_manager import create_task, list_tasks

@pytest.mark.asyncio
async def test_create_task():
    result = await create_task("test_user", "Test Task", "high")
    assert "✅" in result
    assert "TASK-001" in result

@pytest.mark.asyncio
async def test_list_empty():
    result = await list_tasks("new_user")
    assert result["tasks"] == []
    assert "ainda não tem tarefas" in result["message"]
```

---

## 🚀 Dicas de Sucesso

### ✅ **DO's - Faça:**

```mermaid
graph TD
    A[✅ Use server_two_way.py como base]
    B[✅ Mantenha session/user management]
    C[✅ Implemente two-way quando fizer sentido]
    D[✅ Teste com Chrome/Firefox]
    E[✅ Documente suas tools claramente]
    F[✅ Use tipos Python para parâmetros]
    
    style A fill:#e8f5e8
    style B fill:#e8f5e8
    style C fill:#e8f5e8
```

### ❌ **DON'Ts - Evite:**

```mermaid
graph TD
    A[❌ Reinventar do zero]
    B[❌ Ignorar validações]
    C[❌ Esquecer error handling]
    D[❌ Testar só com Safari]
    E[❌ Tools com nomes genéricos]
    F[❌ Estado global sem isolamento]
    
    style A fill:#ffebee
    style B fill:#ffebee
    style C fill:#ffebee
```

---

## 🎯 Checklist Final

Antes de publicar seu MCP:

- [ ] **Funciona** com Inspector no Chrome/Firefox?
- [ ] **Session management** para múltiplos usuários?
- [ ] **Error handling** em todas as tools?
- [ ] **Documentação** clara com exemplos?
- [ ] **Two-way** implementado onde faz sentido?
- [ ] **Testes** básicos passando?
- [ ] **README** com instruções de uso?
- [ ] **Porta** não conflita (não usa 8080)?

---

## 📚 Recursos Adicionais

### 🔗 **Links úteis:**
- [FastMCP Docs](https://github.com/jlowin/fastmcp)
- [MCP Specification](https://modelcontextprotocol.io)
- [Nosso Discord](#) (em breve)

### 📂 **Exemplos no MCP Factory:**
- `hello_world/` - Exemplo mais simples
- `ping_pong/` - Comunicação básica
- `two_way/` - Two-way completo
- `debug/` - Tools de debug

---

## 🎉 Parabéns!

Você criou seu próprio MCP! Agora você pode:

1. **Expandir** com mais funcionalidades
2. **Compartilhar** no GitHub
3. **Contribuir** para o MCP Factory
4. **Criar** outros MCPs usando este como base

> 💡 **Lembre-se:** O MCP Factory existe para facilitar sua jornada. Use, modifique, e compartilhe!