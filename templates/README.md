# 🎯 MCP Server Templates

> **Production-ready skeletons** for quickly creating new MCP servers

## 🚀 Quick Start

### 📋 **Prerequisites**
```bash
# Install required dependencies
pip install fastmcp pydantic uvicorn httpx

# Or using uv (recommended)
uv add fastmcp pydantic uvicorn httpx

# Or from project root
pip install -r requirements.txt
```

### 🎯 **Choose Your Template**

| Template | Best For | Features | Lines |
|----------|----------|----------|-------|
| **🌱 starter.py** | Learning & Simple projects | Basic tools, clean structure | ~60 |
| **🔄 interactive.py** | Conversational apps | Two-way communication, sessions | ~120 |
| **🚀 production.py** | Enterprise applications | All MCP features, error handling | ~200+ |

### ⚡ **Usage**
```bash
# 1. Copy template
cp templates/starter.py src/servers/my_project/server.py

# 2. Customize
# - Change SERVER_NAME and SERVER_DESCRIPTION
# - Adapt tools for your use case
# - Modify port if needed

# 3. Run
cd src/servers/my_project/
uv run python server.py

# 4. Test with Inspector
./scripts/start-inspector.sh
# Connect: Streamable HTTP → http://127.0.0.1:8080/mcp/
```

---

## 🌱 **starter.py** - Basic MCP Server

**Perfect for:**
- 📚 Learning MCP basics
- 🛠️ Simple tools and utilities
- 🎯 Quick prototypes

**Includes:**
- ✅ Clean structure with sections
- ✅ 2 example tools (hello, calculator)
- ✅ Proper error handling
- ✅ Clear comments and documentation

**Code Structure:**
```python
# 📦 IMPORTS & SETUP
# ⚙️ CONFIGURATION  
# 🛠️ TOOLS SECTION
# 🏃 SERVER STARTUP
```

---

## 🔄 **interactive.py** - Two-Way Communication

**Perfect for:**
- 💬 Conversational assistants
- 📋 Interactive surveys/forms
- 🎯 Step-by-step wizards

**Includes:**
- ✅ Session management system
- ✅ Bidirectional communication (`server.ask_user()`)
- ✅ Multi-step conversation flow
- ✅ User data persistence

**Key Features:**
```python
# Session management
session = initialize_session(user_id)

# Ask questions back to client
return server.ask_user(user_id, "What's your name?")

# Store user data
session["data"]["name"] = response
```

---

## 🚀 **production.py** - Complete MCP Server

**Perfect for:**
- 🏢 Enterprise applications
- 🔧 Complex business logic
- 📊 External API integrations

**Includes:**
- ✅ **All MCP capabilities**: Tools, Resources, Prompts, Sampling
- ✅ **Error handling**: Try/catch with logging
- ✅ **Data models**: Pydantic validation
- ✅ **External APIs**: HTTP client with timeout
- ✅ **Session management**: Multi-user support
- ✅ **Production logging**: Structured logging

**Full Structure:**
```python
# 📦 IMPORTS & SETUP
# ⚙️ CONFIGURATION
# 📋 DATA MODELS
# 🗂️ SESSION MANAGEMENT
# 🛠️ TOOLS SECTION
# 📁 RESOURCES SECTION
# 💬 PROMPTS SECTION  
# 🎲 SAMPLING SECTION
# 🏃 SERVER STARTUP
```

---

## 🔧 **Common Customizations**

### **Basic Configuration**
```python
# Change these in any template
SERVER_NAME = "My Awesome Server"
SERVER_DESCRIPTION = "Does amazing things"
SERVER_PORT = 8081  # If 8080 is busy
```

### **Adding New Tools**
```python
@server.tool()
async def my_custom_tool(param: str) -> str:
    """
    Description of what your tool does
    
    Args:
        param: Parameter description
        
    Returns:
        str: Return value description
    """
    # Your logic here
    return f"Result: {param}"
```

### **Session Management (Interactive & Production)**
```python
# Get user session
session = initialize_session(user_id)

# Store data
session["data"]["key"] = "value"

# Ask questions back
return server.ask_user(user_id, "Your question here?")
```

---

## 📚 **Template Dependencies**

### **All Templates:**
- `fastmcp>=0.3.0` - Main MCP framework

### **Production Template Additional:**
- `pydantic>=2.0.0` - Data validation
- `httpx>=0.24.0` - HTTP client for APIs
- `uvicorn>=0.20.0` - ASGI server

### **Optional (uncomment if needed):**
- `aiohttp>=3.8.0` - Alternative HTTP client
- `websockets>=11.0.0` - WebSocket transport
- `asyncio-mqtt>=0.16.0` - MQTT transport

---

## ⚠️ **Troubleshooting**

### 🚫 **Port Already in Use**
```bash
# Find what's using the port
lsof -i :8080

# Kill process
lsof -ti :8080 | xargs kill -9

# Or change port in template
SERVER_PORT = 8081
```

### 🌐 **CORS Issues**
- ✅ **Use Chrome or Firefox** 
- ❌ **Safari blocks** due to CORS policy
- ✅ **Correct URL:** `http://127.0.0.1:8080/mcp/`

### 🔗 **Inspector Won't Connect**
- ✅ **Transport:** Select "Streamable HTTP"
- ✅ **URL:** `http://127.0.0.1:8080/mcp/` (with trailing slash)
- ✅ **Server running:** Check terminal output

---

## 🎯 **Development Workflow**

### 1. **Choose Template**
- **Learning?** → `starter.py`
- **Conversational?** → `interactive.py`  
- **Production app?** → `production.py`

### 2. **Setup Project**
```bash
# Copy template
cp templates/[template].py src/servers/my_project/server.py

# Install dependencies
pip install fastmcp pydantic uvicorn httpx
```

### 3. **Customize**
- Change `SERVER_NAME` and `SERVER_DESCRIPTION`
- Adapt existing tools or add new ones
- Configure port if needed

### 4. **Test & Iterate**
```bash
# Run server
cd src/servers/my_project/
uv run python server.py

# Test with Inspector
./scripts/start-inspector.sh
```

---

## 📖 **Complete Documentation**

For detailed guides and advanced topics:

- **[Quick Start Guide](../docs/pt-br/two-way/02-quick-start.md)** - Test in 5 minutes
- **[Understanding Existing Code](../docs/pt-br/two-way/03-entendendo-servidor-existente.md)** - Code analysis
- **[Developing New MCP](../docs/pt-br/two-way/04-desenvolvendo-novo-mcp.md)** - Complete tutorial
- **[Multiple Clients](../docs/pt-br/two-way/05-multiplos-clientes.md)** - Scaling patterns

---

## 🚀 **Template Benefits**

✅ **Copy-Paste Ready** - Working code from day one  
✅ **Well Commented** - Understand every part  
✅ **Organized Structure** - Easy to navigate and modify  
✅ **Production Patterns** - Best practices included  
✅ **Error Handling** - Robust and reliable  
✅ **Scalable Design** - Grows with your needs  

---

> 💡 **Pro Tip:** Start with `starter.py` to learn, then upgrade to `interactive.py` or `production.py` as your project grows!