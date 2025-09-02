#!/usr/bin/env python3
"""
👤 FASTMCP CLIENT - Ultra Simple Version
🎯 Goal: Demonstrate basic FastMCP client concepts
📡 Transport: STDIO (client manages server subprocess)
⚡ Framework: FastMCP (simplified syntax)

📚 KEY CONCEPTS:
1. Single import (Client)
2. Create client in 1 line
3. Automatic connection management
4. Simplified tool calls
5. Automatic cleanup
"""

import asyncio
# 1️⃣ SINGLE IMPORT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from fastmcp import Client

# 🔍 EXPLANATION:
# - Client is the main class to connect to MCP servers
# - We don't need to import ClientSession, StdioServerParameters, etc.
# - FastMCP abstracts all connection complexity

async def main():
    print("👤 FastMCP client ultra simple starting...")
    
    # 2️⃣ CREATE CLIENT (1 LINE!)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    client = Client("src/servers/ping_pong/server_fastmcp_stdio_min.py")
    
    # 🔍 EXPLANATION:
    # - Client() with .py file path = automatic STDIO
    # - FastMCP automatically detects transport
    # - No need to configure StdioServerParameters
    # - No need to specify command/arguments
    
    # IN PURE MCP would be necessary:
    # server_params = StdioServerParameters(
    #     command="uv",
    #     args=["run", "python", "src/servers/ping_pong/server_fastmcp_stdio_min.py"]
    # )
    
    # 3️⃣ CONNECTION CONTEXT (AUTOMATIC!)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    async with client:
        print("✅ Connected to FastMCP server!")
        
        # 🔍 EXPLANATION:
        # - async with client: automatically manages:
        #   1. Start server subprocess
        #   2. Establish STDIO connection
        #   3. Perform MCP handshake
        #   4. Clean up connection at the end
        
        # IN PURE MCP would be necessary:
        # async with stdio_client(server_params) as streams:
        #     read, write = streams
        #     async with ClientSession(read, write) as session:
        #         await session.initialize()
        
        # 4️⃣ CALL TOOL (SIMPLE!)
        # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        resultado = await client.call_tool("ping", {"message": "FastMCP Test"})
        
        # 🔍 EXPLANATION:
        # - call_tool() is direct: tool name + arguments
        # - FastMCP already returns processed result
        # - No need to extract .content[0].text manually
        
        print(f"📥 Response: {resultado}")
        
        # IN PURE MCP would be necessary:
        # result = await session.call_tool("ping", {"message": "test"})
        # response_text = result.content[0].text
        
    print("✅ Disconnected! Server terminated automatically.")

# 5️⃣ STANDARD EXECUTION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
if __name__ == "__main__":
    asyncio.run(main())

# 📊 FINAL COMPARISON:
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Pure MCP:    ~25 lines of effective code
# FastMCP:     ~6 lines of effective code
# Reduction:   76% less code!
#
# Identical functionalities:
# ✅ Same STDIO connection
# ✅ Same MCP protocol  
# ✅ Same functionality
# ✅ Much more readable! 