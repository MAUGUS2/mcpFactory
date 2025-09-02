# 🌱 Basic MCP Server - Starter Template
# Copy this template and customize for your project

# ═══════════════════════════════════════════════════════════════
# 📦 IMPORTS & SETUP
# ═══════════════════════════════════════════════════════════════
from fastmcp import FastMCP

# ═══════════════════════════════════════════════════════════════
# ⚙️ CONFIGURATION
# ═══════════════════════════════════════════════════════════════
SERVER_NAME = "MY_BASIC_SERVER"  # Change this to your server name
SERVER_DESCRIPTION = "A basic MCP server"  # Describe what your server does
SERVER_PORT = 8080  # Change if port is already in use

# Initialize FastMCP server
server = FastMCP(SERVER_NAME)

# ═══════════════════════════════════════════════════════════════
# 🛠️ TOOLS SECTION
# ═══════════════════════════════════════════════════════════════

@server.tool()
async def hello_tool(name: str) -> str:
    """
    Example basic tool - replace with your own
    
    Args:
        name: User's name
        
    Returns:
        str: Greeting message
    """
    return f"Hello, {name}! This is your MCP server."

@server.tool() 
async def calculate_tool(a: float, b: float, operation: str = "add") -> float:
    """
    Example calculation tool - demonstrates different parameter types
    
    Args:
        a: First number
        b: Second number
        operation: Operation type (add, subtract, multiply, divide)
        
    Returns:
        float: Calculation result
    """
    operations = {
        "add": a + b,
        "subtract": a - b,
        "multiply": a * b,
        "divide": a / b if b != 0 else 0
    }
    
    return operations.get(operation, 0)

# ═══════════════════════════════════════════════════════════════
# 🏃 SERVER STARTUP
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print(f"🚀 Starting {SERVER_NAME}...")
    print(f"📡 Server will be available at: http://127.0.0.1:{SERVER_PORT}/mcp/")
    print("🔍 Connect with MCP Inspector using 'Streamable HTTP' transport")
    
    # Start the server
    server.run(port=SERVER_PORT)