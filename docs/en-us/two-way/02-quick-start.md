# ⚡ Quick Start - Two-Way Communication

> **Test two-way communication in 5 minutes** with a working example

## 🎯 What you'll accomplish

In just 5 minutes you'll have:
- ✅ **Two-way server running** locally
- ✅ **Visual interface** to test communication  
- ✅ **Interactive conversation** with questions and answers
- ✅ **Session management** working

---

## 🚀 Step 1: Start the Server (1 minute)

```bash
# Navigate to the two-way server
cd ~/Projects/mcpFactory/src/servers/two_way/fastmcp

# Start the server
uv run python server_two_way.py
```

**Expected output:**
```
🚀 Starting FastMCP Two-Way Server...
📡 Server running on: http://127.0.0.1:8080/mcp/
🔄 Two-way communication enabled
✅ Server ready for connections!
```

⚠️ **Keep this terminal open!** The server needs to stay running.

---

## 🌐 Step 2: Launch MCP Inspector (1 minute)

**Option A: Clean Inspector (Recommended)**
```bash
# In a new terminal
cd ~/Projects/mcpFactory
./scripts/start-inspector.sh
```

**Option B: Silent Inspector**
```bash
./scripts/start-inspector-silent.sh
```

**Expected result:** Browser opens automatically on `localhost:6274`

### ⚠️ **CORS Warning**
- ✅ **Use Chrome or Firefox** - Works perfectly
- ❌ **Safari blocks** - CORS policy issue
- 💡 **Solution**: The scripts automatically open the correct browser

---

## 🔗 Step 3: Connect to Server (30 seconds)

In the Inspector interface:

1. **Transport**: Select `Streamable HTTP`
2. **URL**: Enter `http://127.0.0.1:8080/mcp/`
3. **Click**: `Connect`

**Expected result:**
```
✅ Connected to MCP server
🛠️ Available tools: start_survey, answer_question, get_survey_results...
```

---

## 🎮 Step 4: Test Interactive Survey (2 minutes)

### 🎯 **Start a Survey**

1. **Tool**: `start_survey`
2. **Parameters**:
   ```json
   {
     "session_id": "test_user_123"
   }
   ```
3. **Click**: `Call Tool`

**Server Response:**
```
👋 Welcome to our interactive survey!

❓ What's your name?
```

### 💬 **Answer Questions**

1. **Tool**: `answer_question`  
2. **Parameters**:
   ```json
   {
     "session_id": "test_user_123",
     "response": "John"
   }
   ```

**Server Response:**
```
🎉 Nice to meet you, John!

❓ How many years of experience do you have with programming?
- 0-1 years
- 2-5 years  
- 5+ years
```

### 🔄 **Continue the Conversation**

1. **Tool**: `answer_question`
2. **Parameters**:
   ```json
   {
     "session_id": "test_user_123", 
     "response": "2-5 years"
   }
   ```

**Server Response:**
```
🎯 Great! With 2-5 years you're in the intermediate level.

❓ What's your main role?
- Developer
- DevOps
- Manager
- Other
```

---

## 🔍 Step 5: Explore More Features (30 seconds)

### 📊 **Get Survey Results**
```json
{
  "session_id": "test_user_123"
}
```

**Response:**
```json
{
  "session_id": "test_user_123",
  "status": "in_progress",
  "responses": {
    "name": "John",
    "experience": "2-5 years",
    "role": "Developer"
  },
  "current_question": 4,
  "completion": "75%"
}
```

### 🖥️ **Server Information**
```json
Tool: get_server_info
Parameters: {}
```

**Response:**
```json
{
  "status": "running",
  "active_sessions": ["test_user_123"],
  "total_connections": 1,
  "uptime": "5m 23s",
  "version": "1.0.0"
}
```

---

## ✅ Success! You've Experienced Two-Way Communication

### 🎉 **What You Just Did**

- 🔄 **Bidirectional Flow**: Server asked questions, you responded
- 🧠 **Session Management**: Your answers were remembered
- 💬 **Context Awareness**: Each question built on previous answers
- 🎯 **Personalized Experience**: Responses adapted to your input

### 🎯 **Key Two-Way Patterns You Saw**

1. **Initialize** → Server creates session
2. **Ask** → Server poses contextual question  
3. **Respond** → Client provides answer
4. **Adapt** → Server adjusts next question based on response
5. **Continue** → Process repeats until completion

---

## 🚀 What's Next?

### 🤔 **Want to understand how it works?**
➡️ **[Understanding the Server](03-understanding-existing-server.md)** - Code analysis

### 🛠️ **Ready to build your own?**  
➡️ **[Developing New MCP](04-developing-new-mcp.md)** - Complete tutorial

### 👥 **Need multiple users?**
➡️ **[Multiple Clients](05-multiple-clients.md)** - Scaling patterns

### 💡 **Want more examples?**
➡️ **[Practical Use Cases](06-practical-use-cases.md)** - Functional examples

---

## 🐛 Troubleshooting

### ❌ **"Connection failed"**
- ✅ Check server is running: `ps aux | grep python`
- ✅ Verify URL: `http://127.0.0.1:8080/mcp/` (with `/` at end)
- ✅ Use Chrome/Firefox, not Safari

### ❌ **"Port already in use"**
```bash
# Kill existing process
lsof -ti :8080 | xargs kill -9

# Or change port in server_two_way.py
SERVER_PORT = 8081
```

### ❌ **"uv not found"**
```bash
# Install uv
pip install uv

# Or use regular python
python server_two_way.py
```

### ❌ **Inspector won't open**
```bash
# Manual launch
npx @modelcontextprotocol/inspector@latest
# Then connect to: http://127.0.0.1:8080/mcp/
```

---

## 🎯 Quick Summary

```mermaid
graph TD
    A[🚀 Start Server] --> B[🌐 Launch Inspector]
    B --> C[🔗 Connect]
    C --> D[🎮 Test Survey]
    D --> E[🎉 Two-Way Magic!]
    
    style E fill:#e8f5e8
```

> 💡 **In 5 minutes** you experienced the power of two-way communication - servers that think and ask intelligent questions!

**Next**: Dive deeper into [Understanding the Server](03-understanding-existing-server.md) to see how the magic works.