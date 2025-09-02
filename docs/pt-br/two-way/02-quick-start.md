# ⚡ Quick Start - Two-Way em 5 Minutos

> **Veja a mágica acontecer** - Teste comunicação bidirectional sem complicações

## 🎯 O que vamos fazer

```mermaid
graph LR
    A[🚀 Iniciar<br/>Servidor] --> B[🌐 Abrir<br/>Inspector]
    B --> C[🔗 Conectar] --> D[🎮 Testar<br/>Two-Way]
    D --> E[🎉 Funcionou!]
    
    style A fill:#e3f2fd
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#e8f5e8
```

**Tempo estimado:** ⏱️ 5 minutos  
**Pré-requisitos:** Python 3.11+ e Node.js

---

## 🚀 Passo 1: Iniciar o Servidor

```bash
# 📁 Navegue para o diretório
cd ~/Projects/mcpFactory/src/servers/two_way/fastmcp

# 🎯 Execute o servidor
uv run python server_two_way.py
```

### ✅ Você deve ver isso:

```
╭─ FastMCP 2.0 ────────────────────────────────────────────────────╮
│    🖥️  Server name:     FastMCP Two-Way Interactive Survey Server │
│    📦 Transport:       Streamable-HTTP                           │
│    🔗 Server URL:      http://127.0.0.1:8080/mcp/              │
╰──────────────────────────────────────────────────────────────────╯

🔄 [TWO_WAY] Server ready for interactive sessions
```

> 💡 **Dica**: Mantenha este terminal aberto! O servidor precisa ficar rodando.

---

## 🌐 Passo 2: Abrir o Inspector

### ⚠️ **IMPORTANTE: Use Chrome ou Firefox**

```mermaid
graph LR
    Safari[🧭 Safari] -->|❌ CORS Block| Inspector
    Chrome[🌐 Chrome] -->|✅ Funciona| Inspector
    Firefox[🦊 Firefox] -->|✅ Funciona| Inspector
    
    style Safari fill:#ffebee
    style Chrome fill:#e8f5e8
    style Firefox fill:#e8f5e8
```

**Em um novo terminal:**

```bash
# 📁 Volte para o diretório principal
cd ~/Projects/mcpFactory

# 🚀 Execute o inspector limpo
./scripts/start-inspector.sh
```

### ✅ Resultado esperado:

```
🔗 Connecting to: http://127.0.0.1:8080/mcp/
🌐 Opening browser: http://localhost:6274

✅ Server is running
🚀 Starting MCP Inspector...
✅ Inspector is ready! Press Ctrl+C to stop
```

**Browser abre automaticamente** em `http://localhost:6274` 🎉

---

## 🔗 Passo 3: Conectar no Inspector

### 📋 No browser que abriu:

1. **Transport Type**: Selecione `Streamable HTTP` 
2. **URL**: Digite `http://127.0.0.1:8080/mcp/`
3. **Clique**: `Connect` 

### ✅ Sucesso se você ver:

```mermaid
graph TD
    A[🟢 Connected] --> B[📋 Tools aparecem]
    B --> C[start_survey]
    B --> D[answer_question]  
    B --> E[get_survey_results]
    B --> F[ask_question]
    B --> G[get_server_info]
```

---

## 🎮 Passo 4: Testar Two-Way Communication

### 🎯 Teste Principal: Survey Interativo

1. **Na aba "Tools"** do Inspector
2. **Encontre**: `start_survey`
3. **Clique** no tool
4. **Preencha**: `session_id` com `"teste"`
5. **Clique**: `Run Tool`

### 🎭 O que vai acontecer:

```mermaid
sequenceDiagram
    participant Você as 👤 Você
    participant Inspector as 🌐 Inspector
    participant Servidor as 🖥️ Servidor
    
    Você->>Inspector: Executa start_survey
    Inspector->>Servidor: start_survey(session_id="teste")
    Servidor->>Inspector: "Qual seu nome?"
    Inspector->>Você: 📝 Campo para responder
    Você->>Inspector: "João"
    Inspector->>Servidor: Resposta: "João"
    Servidor->>Inspector: "Olá João! Quantos anos de experiência?"
    Inspector->>Você: 📝 Próxima pergunta
    
    Note over Você,Servidor: 🔄 Conversa continua!
```

### 💬 Exemplo de Interação:

```
🤖 Servidor pergunta: "Qual é o seu nome?"
👤 Você responde: "Maria"

🤖 Servidor pergunta: "Olá Maria! Quantos anos de programação você tem?"
👤 Você escolhe: "2-5 anos"

🤖 Servidor pergunta: "Em que tipo de projetos trabalha?"
👤 Você escolhe: "AI/ML"

🎉 Servidor: "Obrigado Maria! Survey concluído"
```

---

## 🎉 Parabéns! Funcionou!

### 🏆 Você acabou de experimentar:

✅ **Comunicação Bidirectional** - Servidor fez perguntas pra você!  
✅ **Session Management** - Servidor lembrou das suas respostas  
✅ **StreamableHTTP** - Tudo funcionando via web  
✅ **Interactive Tools** - Tools que conversam de volta  

### 🔍 Explore Mais:

1. **Teste outros tools**: `get_survey_results`, `ask_question`
2. **Abra outra aba** do browser - múltiplas sessões simultâneas!
3. **Veja o terminal** do servidor - logs em tempo real

---

## 🤔 E se algo deu errado?

### ❌ **Servidor não inicia**
```bash
# Verifique se a porta está livre
lsof -i :8080

# Se estiver ocupada, mate o processo
lsof -ti :8080 | xargs kill -9
```

### ❌ **Inspector não conecta**
- ✅ Confirme a URL: `http://127.0.0.1:8080/mcp/` (com `/` no final)
- ✅ Transport Type: `Streamable HTTP`
- ✅ Servidor está rodando (veja o terminal)

### ❌ **Browser não abre**
```bash
# Abra manualmente
open http://localhost:6274  # macOS
# ou 
xdg-open http://localhost:6274  # Linux
```

---

## 🚀 Próximos Passos

### 🎓 **Quer entender como funciona?**
➡️ **[Conceitos Fundamentais](01-conceitos-fundamentais.md)**

### 🔧 **Quer criar seu próprio servidor?**
➡️ **[Primeiro Servidor](03-primeiro-servidor.md)**

### 🤖 **Interesse em múltiplos clientes?**
➡️ **[Múltiplos Clientes](04-multiplos-clientes.md)**

### 💻 **Quer testar via terminal?**
```bash
cd src/clients/two_way/fastmcp
uv run python client_two_way.py
```

---

## 🎯 Resumo Visual

```mermaid
mindmap
  root((Quick Start ✅))
    Servidor
      FastMCP
      Port 8080
      Two-Way Tools
    Inspector  
      Browser UI
      Visual Testing
      Real-time
    Testes
      Survey Interativo
      Múltiplas Sessões
      Logs em Tempo Real
```

> 🎉 **Parabéns!** Você agora sabe como funciona MCP Two-Way na prática!