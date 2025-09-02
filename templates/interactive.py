# 🔄 Two-Way Communication MCP Server - Interactive Template
# Copy this template for servers that need to ask questions back to clients

# ═══════════════════════════════════════════════════════════════
# 📦 IMPORTS & SETUP
# ═══════════════════════════════════════════════════════════════
from fastmcp import FastMCP
from typing import Dict, Any

# ═══════════════════════════════════════════════════════════════
# ⚙️ CONFIGURATION
# ═══════════════════════════════════════════════════════════════
SERVER_NAME = "MY_INTERACTIVE_SERVER"  # Change this to your server name
SERVER_DESCRIPTION = "A two-way communication MCP server"  # Describe what your server does
SERVER_PORT = 8080  # Change if port is already in use

# Initialize FastMCP server
server = FastMCP(SERVER_NAME)

# ═══════════════════════════════════════════════════════════════
# 🗂️ SESSION MANAGEMENT
# ═══════════════════════════════════════════════════════════════

# Global sessions storage - use database in production
sessions: Dict[str, Dict[str, Any]] = {}

def initialize_session(user_id: str) -> Dict[str, Any]:
    """
    Initialize or get existing session for a user
    
    Args:
        user_id: Unique identifier for the user
        
    Returns:
        Dict containing user session data
    """
    if user_id not in sessions:
        sessions[user_id] = {
            "data": {},
            "step": 0,
            "created": True
        }
        print(f"📝 New session created for user: {user_id}")
    
    return sessions[user_id]

# ═══════════════════════════════════════════════════════════════
# 🛠️ TOOLS SECTION
# ═══════════════════════════════════════════════════════════════

@server.tool()
async def start_conversation(user_id: str, response: str = None) -> str:
    """
    Start an interactive conversation with the user
    
    Args:
        user_id: Unique identifier for the user
        response: User's response to previous question (optional)
        
    Returns:
        str: Response or next question for the user
    """
    session = initialize_session(user_id)
    
    # First call - ask initial question
    if session["step"] == 0:
        session["step"] = 1
        return server.ask_user(user_id, "What's your name?")
    
    # Second call - process name and ask next question
    elif session["step"] == 1 and response:
        session["data"]["name"] = response
        session["step"] = 2
        return server.ask_user(user_id, f"Nice to meet you, {response}! What's your favorite color?")
    
    # Third call - process color and finish
    elif session["step"] == 2 and response:
        session["data"]["color"] = response
        session["step"] = 3
        return f"Great! I'll remember that {session['data']['name']} likes {response}."
    
    return "Conversation completed! Call start_conversation again to restart."

@server.tool()
async def get_user_info(user_id: str) -> Dict[str, Any]:
    """
    Get stored information for a user
    
    Args:
        user_id: Unique identifier for the user
        
    Returns:
        Dict containing user's stored information
    """
    session = sessions.get(user_id, {})
    return session.get("data", {"message": "No data stored for this user"})

@server.tool()
async def reset_session(user_id: str) -> str:
    """
    Reset user session (clear all stored data)
    
    Args:
        user_id: Unique identifier for the user
        
    Returns:
        str: Confirmation message
    """
    if user_id in sessions:
        del sessions[user_id]
        return f"Session reset for user: {user_id}"
    
    return f"No session found for user: {user_id}"

# ═══════════════════════════════════════════════════════════════
# 🏃 SERVER STARTUP
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print(f"🚀 Starting {SERVER_NAME}...")
    print(f"📡 Server will be available at: http://127.0.0.1:{SERVER_PORT}/mcp/")
    print("🔍 Connect with MCP Inspector using 'Streamable HTTP' transport")
    print("💡 Try: start_conversation with user_id parameter")
    
    # Start the server
    server.run(port=SERVER_PORT)