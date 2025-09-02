# 🔍 Entendendo o Servidor Two-Way Existente

> **Explore e entenda** como funciona o servidor two-way que já está pronto no MCP Factory

## 🎯 O que vamos explorar

```mermaid
graph TD
    A[📂 server_two_way.py] --> B[🔍 Analisar Código]
    B --> C[🧠 Entender Fluxo]
    C --> D[🛠️ Testar Features]
    D --> E[💡 Usar como Base]
    
    style A fill:#e3f2fd
    style C fill:#fff3e0
    style E fill:#e8f5e8
```

**Objetivo:** Entender completamente o servidor existente para usar como base para seus próprios MCPs

---

## 📂 Localização e Estrutura

### 📍 **Onde está o servidor:**
```bash
mcpFactory/
└── src/
    └── servers/
        └── two_way/
            └── fastmcp/
                └── server_two_way.py  # 🎯 Nosso servidor
```

### 🏗️ **Arquitetura do Servidor:**

```python
# Estrutura principal do server_two_way.py

from fastmcp import FastMCP

# 1️⃣ Criação do servidor
server = FastMCP("FastMCP Two-Way Interactive Survey Server")

# 2️⃣ Session management (múltiplos clientes)
sessions = {}

# 3️⃣ Tools implementados
@server.tool()
async def start_survey(session_id: str) -> str
@server.tool()
async def ask_question(question: str, session_id: str) -> str
@server.tool()
async def answer_question(answer: str, session_id: str) -> str
@server.tool()
async def get_survey_results(session_id: str) -> dict
@server.tool()
async def get_server_info() -> dict

# 4️⃣ Execução com StreamableHTTP
server.run(transport="streamable-http", port=8080)
```

---

## 🔄 Como Funciona o Two-Way

### 📊 **Fluxo de Comunicação:**

```mermaid
sequenceDiagram
    participant C as 👤 Cliente
    participant S as 🖥️ Servidor
    participant SS as 📦 Session Store
    
    C->>S: start_survey("user123")
    S->>SS: Cria sessão "user123"
    S->>C: "Qual é o seu nome?"
    
    C->>S: answer_question("João", "user123")
    S->>SS: Armazena resposta
    S->>C: "Olá João! Qual sua experiência?"
    
    C->>S: answer_question("5 anos", "user123")
    S->>SS: Armazena resposta
    S->>C: "Obrigado! Survey completo"
    
    C->>S: get_survey_results("user123")
    S->>SS: Busca dados da sessão
    S->>C: {nome: "João", exp: "5 anos"}
```

### 🧠 **Session Management:**

```python
# Como o servidor gerencia múltiplas sessões

sessions = {
    "user123": {
        "survey_data": {
            "nome": "João",
            "experiencia": "5 anos"
        },
        "current_question": 3,
        "completed": False
    },
    "user456": {
        "survey_data": {
            "nome": "Maria"
        },
        "current_question": 2,
        "completed": False
    }
}
```

---

## 🧪 Testando o Servidor

### ⚠️ **IMPORTANTE: Problema de CORS com Safari**

```mermaid
graph LR
    A[🧭 Safari] -->|❌ CORS Block| B[MCP Inspector]
    C[🌐 Chrome] -->|✅ Funciona| B
    D[🦊 Firefox] -->|✅ Funciona| B
    
    style A fill:#ffebee
    style C fill:#e8f5e8
    style D fill:#e8f5e8
```

**⚠️ Aviso sobre CORS:**
- **Safari**: Bloqueia conexões por política CORS restritiva
- **Solução**: Use **Chrome** ou **Firefox**
- **Alternativa**: Cliente Python não tem problemas de CORS

### 🚀 **Passo 1: Iniciar o Servidor**

```bash
cd ~/Projects/mcpFactory/src/servers/two_way/fastmcp
uv run python server_two_way.py
```

**Saída esperada:**
```
╭─ FastMCP 2.0 ────────────────────────────────────────────────────╮
│    🖥️  Server name:     FastMCP Two-Way Interactive Survey Server │
│    📦 Transport:       Streamable-HTTP                           │
│    🔗 Server URL:      http://127.0.0.1:8080/mcp/              │
╰──────────────────────────────────────────────────────────────────╯

🔄 [TWO_WAY] Server ready for interactive sessions
```

### 🌐 **Passo 2: Conectar com Inspector**

```bash
# Terminal separado
cd ~/Projects/mcpFactory
./scripts/start-inspector.sh
```

**No Browser (Chrome/Firefox):**
1. Transport: `Streamable HTTP`
2. URL: `http://127.0.0.1:8080/mcp/` (com `/` no final!)
3. Click: `Connect`

### 🎮 **Passo 3: Testar as 5 Tools**

#### 1️⃣ **start_survey**
```json
{
  "session_id": "teste123"
}
```
**Resposta:** Inicia survey e faz primeira pergunta

#### 2️⃣ **answer_question**
```json
{
  "answer": "João Silva",
  "session_id": "teste123"
}
```
**Resposta:** Processa resposta e faz próxima pergunta

#### 3️⃣ **ask_question**
```json
{
  "question": "Qual seu framework favorito?",
  "session_id": "teste123"
}
```
**Resposta:** Pergunta customizada fora do fluxo

#### 4️⃣ **get_survey_results**
```json
{
  "session_id": "teste123"
}
```
**Resposta:** Retorna todas as respostas da sessão

#### 5️⃣ **get_server_info**
```json
{}
```
**Resposta:** Status do servidor e sessões ativas

---

## 💡 Insights do Código

### 🎯 **Pontos Fortes do Design:**

1. **Session Isolation**
   ```python
   # Cada cliente tem sua própria sessão
   if session_id not in sessions:
       sessions[session_id] = {"survey_data": {}}
   ```

2. **Error Handling**
   ```python
   # Validação robusta
   if not session_id:
       return "❌ Session ID é obrigatório"
   ```

3. **Interactive Flow**
   ```python
   # Servidor faz perguntas baseadas em respostas
   if not sessions[session_id]["survey_data"].get("name"):
       return "Qual é o seu nome?"
   ```

4. **Clean Response Format**
   ```python
   # Respostas estruturadas e claras
   return {
       "status": "success",
       "data": survey_data,
       "message": "Survey completo!"
   }
   ```

### 🔧 **Técnicas Reutilizáveis:**

```python
# 1. Decorator para tools
@server.tool()
async def minha_tool(parametro: str) -> str:
    return f"Processando: {parametro}"

# 2. Session management pattern
sessions = {}  # Dicionário global

# 3. StreamableHTTP config
server.run(
    transport="streamable-http",
    port=8080  # Porta configurável
)

# 4. Resposta interativa
return "❓ Pergunta para o usuário"  # Servidor pergunta
```

---

## 🛠️ Modificando para Seu Uso

### 📝 **Exemplo: Adaptando para Chatbot de Suporte**

```python
# Baseado em server_two_way.py

from fastmcp import FastMCP

server = FastMCP("Suporte Técnico MCP")

# Sessões para múltiplos atendimentos
tickets = {}

@server.tool()
async def abrir_ticket(usuario: str, problema: str) -> str:
    """Abre novo ticket de suporte"""
    ticket_id = f"TKT-{len(tickets)+1:04d}"
    tickets[ticket_id] = {
        "usuario": usuario,
        "problema": problema,
        "status": "aberto",
        "historico": []
    }
    return f"✅ Ticket {ticket_id} aberto. Como posso ajudar especificamente?"

@server.tool()
async def responder_ticket(ticket_id: str, resposta: str) -> str:
    """Usuário responde ao atendente"""
    if ticket_id not in tickets:
        return "❌ Ticket não encontrado"
    
    tickets[ticket_id]["historico"].append({"user": resposta})
    
    # Lógica para próxima pergunta baseada na resposta
    if "senha" in resposta.lower():
        return "🔐 Por segurança, vou enviar instruções por email. Qual email cadastrado?"
    elif "erro" in resposta.lower():
        return "🔍 Que mensagem de erro aparece exatamente?"
    else:
        return "📝 Entendi. Pode dar mais detalhes?"

# Roda igual ao original
server.run(transport="streamable-http", port=8080)
```

---

## 🚨 Troubleshooting Comum

### ❌ **Problema: CORS no Safari**
```
Erro: Failed to fetch / CORS policy blocked
```
**✅ Solução:** Use Chrome ou Firefox

### ❌ **Problema: Porta já em uso**
```
Error: Address already in use
```
**✅ Solução:**
```bash
lsof -ti :8080 | xargs kill -9
```

### ❌ **Problema: URL incorreta no Inspector**
```
Connection failed
```
**✅ Solução:** Use `http://127.0.0.1:8080/mcp/` (com `/` no final!)

### ❌ **Problema: Transport incorreto**
```
Invalid transport type
```
**✅ Solução:** Selecione `Streamable HTTP` (não STDIO!)

---

## 📚 Próximos Passos

### 🎯 **Agora que você entende o servidor:**

1. **[🛠️ Crie seu próprio MCP](04-desenvolvendo-novo-mcp.md)** - Tutorial completo
2. **[👥 Teste com múltiplos clientes](05-multiplos-clientes.md)** - Sessões paralelas
3. **[📋 Veja o Roadmap](../../../ROADMAP.md)** - Futuro do projeto

### 💡 **Dicas para Sucesso:**

- ✅ **Use o código existente** como template
- ✅ **Mantenha session management** para múltiplos usuários
- ✅ **Teste sempre com Chrome** para evitar CORS
- ✅ **StreamableHTTP** é o padrão moderno
- ✅ **Documente suas tools** claramente

---

## 🎯 Resumo

```mermaid
mindmap
  root((server_two_way.py))
    Características
      5 Tools interativas
      Session Management
      StreamableHTTP
      FastMCP Framework
    Aprendizados
      CORS (use Chrome)
      URL com / final
      Sessions isoladas
      Respostas interativas
    Reutilizar
      Estrutura base
      Patterns de código
      Error handling
      Session pattern
```

> 💡 **Agora você domina** o servidor two-way existente e pode usar como base para criar seus próprios MCPs!