# 📦 Source Code Structure

## 📁 Directory Organization

```
src/
├── servers/          # MCP server implementations
│   ├── two_way/      # 🔄 Bidirectional communication (main feature)
│   │   ├── fastmcp/  # FastMCP implementation
│   │   └── pure/     # Pure MCP implementation
│   ├── hello_world/  # 👋 Basic MCP example
│   ├── ping_pong/    # 🏓 Simple communication demo
│   └── debug/        # 🐛 Debug and testing tools
│
├── clients/          # MCP client examples
│   └── two_way/      # 🔄 Client for bidirectional communication
│       └── fastmcp/  # FastMCP client implementation
│
└── utils/            # 🛠️ Shared utilities and helpers
```

## 🚀 Quick Start

### 1. **Running the Two-Way Server** (Recommended)
```bash
cd src/servers/two_way/fastmcp
uv run python server_two_way.py

# Output:
# 🚀 Starting FastMCP Two-Way Server...
# 📡 Server running on: http://127.0.0.1:8080/mcp/
```

### 2. **Testing with Inspector**
```bash
# From project root
./scripts/start-inspector.sh

# Connect to: http://127.0.0.1:8080/mcp/
# Transport: Streamable HTTP
```

### 3. **Running Other Servers**
```bash
# Basic hello world
cd src/servers/hello_world
python server.py

# Ping pong demo
cd src/servers/ping_pong  
python server.py

# Debug utilities
cd src/servers/debug
python debug_server.py
```

## 🔧 Server Details

### 🔄 **two_way/** - Bidirectional Communication
**Main innovation of MCP Factory**

**FastMCP Implementation:**
- `server_two_way.py` - Complete bidirectional server
- Session management for multiple users
- Interactive survey system
- Multi-step conversations

**Features:**
- ✅ Server can ask questions back to client
- ✅ Context-aware conversations  
- ✅ Multiple simultaneous users
- ✅ Session isolation and management

**Test with:**
```bash
Tool: start_survey
Parameters: {"session_id": "user123"}
```

### 👋 **hello_world/** - Basic MCP
**Minimal working example**

Simple MCP server demonstrating basic protocol usage without complexity.

### 🏓 **ping_pong/** - Communication Demo  
**Request-response patterns**

Demonstrates different communication patterns and transport methods.

### 🐛 **debug/** - Development Tools
**Debugging and testing utilities**

Tools for MCP server development, testing, and troubleshooting.

## 🔧 Client Implementations

### 🔄 **clients/two_way/fastmcp/**
**Client for bidirectional communication**

- `client_two_way.py` - Interactive client
- Handles server questions
- Session management
- Command-line interface

**Usage:**
```bash
cd src/clients/two_way/fastmcp
uv run python client_two_way.py --session "my_session"
```

## 🛠️ Development Workflow

### 1. **Start Development**
```bash
# 1. Choose your server type
cd src/servers/[server_type]

# 2. Run the server  
uv run python server.py

# 3. Test with inspector or client
./scripts/start-inspector.sh
```

### 2. **Modify and Test**
```bash
# Make changes to server code
# Server auto-reloads on file changes
# Test changes in inspector
```

### 3. **Create New Server**
```bash
# Copy template
cp ../../templates/template_fastmcp_complete.py my_server.py

# Customize for your use case
# Test and iterate
```

## 🎯 Architecture Notes

### **Pure MCP vs FastMCP**
- **Pure MCP**: Lower-level, more control, more complex
- **FastMCP**: Higher-level, easier to use, recommended

### **Transport Methods**
- **HTTP + SSE**: Most compatible, works with Inspector
- **StreamableHTTP**: Modern, bidirectional, recommended  
- **WebSockets**: Real-time, but more complex setup

### **Session Management**
- **Global dictionary**: Simple in-memory storage
- **User isolation**: Separate data per session_id
- **Cleanup**: Manual or automatic session cleanup

## 🔍 Code Examples

### **Basic Tool Definition**
```python
@server.tool()
async def my_tool(parameter: str) -> str:
    """Tool description"""
    return f"Result: {parameter}"
```

### **Two-Way Tool**
```python
@server.tool()
async def interactive_tool(user_id: str, response: str = None) -> str:
    """Tool that can ask questions back"""
    session = initialize_session(user_id)
    
    if "step" not in session["data"]:
        session["data"]["step"] = 1
        return server.ask_user(user_id, "What's your name?")
    
    # Process response and continue...
```

### **Resource Definition**
```python
@server.resource("myapp://data/{item_id}")
async def get_data(item_id: str) -> str:
    """Access to data resources"""
    return f"Data for {item_id}"
```

## 🚀 Next Steps

1. **Explore** the two_way server implementation
2. **Run** examples to understand patterns
3. **Modify** existing servers for your needs
4. **Create** new servers using templates
5. **Read** the comprehensive documentation in `/docs`