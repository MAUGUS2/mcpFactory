#!/usr/bin/env python3
"""
🖥️ FASTMCP STDIO SERVER - Minimal Version
🎯 Goal: Demonstrate basic FastMCP concepts
📡 Transport: STDIO (managed by client)
⚡ Framework: FastMCP (simplified syntax)

📚 KEY CONCEPTS:
1. Single import (FastMCP)
2. Create server in 1 line
3. Tool definition with @decorator
4. Automatic execution with .run()
"""

from fastmcp import FastMCP

# 1️⃣ SINGLE IMPORT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# - FastMCP is the main class that encapsulates the entire MCP server
# - Compare with multiple imports in pure MCP (mcp, asyncio, json, etc.)

# 2️⃣ CREATE SERVER (1 LINE!)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
mcp = FastMCP("FastMCP Ultra Simple Server")
# - FastMCP() creates a complete server automatically
# - Compare with ~15 lines of async setup in pure MCP

# 3️⃣ DEFINE TOOL (ULTRA SIMPLE!)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
@mcp.tool
def ping(message: str) -> str:
    """Responds PONG to any message"""
    return f"PONG: {message}"

# 🎯 EXPLANATION:
# - @mcp.tool automatically:
#   1. Generates JSON schema from type hints
#   2. Registers tool in MCP server
#   3. Handles JSON-RPC communication
#   4. Manages errors automatically
# - Compare with ~25 lines in pure MCP per tool

# 4️⃣ RUN SERVER (1 LINE!)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
if __name__ == "__main__":
    print("🚀 Starting ultra simple FastMCP server...")
    
    # ⚡ ONE LINE to run everything!
    mcp.run()  # Automatically detects STDIO transport
    
    # 🎯 EXPLANATION:
    # - mcp.run() handles:
    #   1. STDIO stream setup
    #   2. JSON-RPC message parsing
    #   3. Tool routing and execution
    #   4. Response formatting
    #   5. Error handling
    # - Compare with ~10 lines of async execution in pure MCP

# 📊 CODE COMPARISON:
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Pure MCP:  ~50 lines (imports, async setup, tool definition, execution)
# FastMCP:   ~10 lines (import, create, define, run)
# Reduction: 80% less code! 