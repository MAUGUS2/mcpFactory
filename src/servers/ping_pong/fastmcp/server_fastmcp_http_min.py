#!/usr/bin/env python3
"""
🖥️ FASTMCP HTTP SERVER - Minimal Version
🎯 Goal: Demonstrate FastMCP HTTP vs STDIO
📡 Transport: HTTP (independent server on port 8080)
⚡ Framework: FastMCP (simplified syntax)

📚 HTTP vs STDIO DIFFERENCES:
1. HTTP: Independent server (persistent)
2. HTTP: Multiple simultaneous clients
3. HTTP: Client connects via URL
4. HTTP: Server must be running BEFORE client
"""

from fastmcp import FastMCP

# 🌐 INDEPENDENT HTTP SERVER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
mcp = FastMCP("FastMCP HTTP Server")

# 📊 Global state (persistent between clients)
ping_count = 0

@mcp.tool
def ping(message: str) -> str:
    """Responds PONG to any message via HTTP"""
    global ping_count
    ping_count += 1
    
    print(f"🌐 PING #{ping_count} received via HTTP: '{message}'")
    response = f"PONG #{ping_count} (HTTP): {message}"
    print(f"📤 Sending: '{response}'")
    return response

@mcp.tool
def get_stats() -> str:
    """HTTP server statistics"""
    return f"HTTP server received {ping_count} total pings"

if __name__ == "__main__":
    print("🌐 Starting FastMCP HTTP server...")
    print("📍 URL: http://127.0.0.1:8080")
    print("🎯 Waiting for client connections...")
    print("=" * 50)
    
    # ⚡ HTTP TRANSPORT
    mcp.run(transport="http", port=8080) 