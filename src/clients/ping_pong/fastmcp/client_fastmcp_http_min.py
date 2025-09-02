#!/usr/bin/env python3
"""
👤 FASTMCP HTTP CLIENT - Ultra Simple Version
🎯 Goal: Demonstrate HTTP vs STDIO differences
📡 Transport: HTTP (connects to independent server)
⚡ Framework: FastMCP (simplified syntax)

📚 HTTP vs STDIO DIFFERENCES:
1. HTTP: Connects via URL (doesn't start server)
2. HTTP: Server must be running BEFORE
3. HTTP: Multiple clients can connect
4. HTTP: Persistent state on server

🔧 CORRECTION: Correct URL + FastMCP initializes automatically
"""

import asyncio
from fastmcp import Client

async def main():
    print("👤 FastMCP HTTP client starting...")
    print("🌐 Connecting to: http://127.0.0.1:8080/mcp/")
    print("📋 NOTE: Server must be running!")
    
    # 🌐 HTTP CLIENT - CORRECT URL WITH /mcp/
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    client = Client("http://127.0.0.1:8080/mcp/")
    
    try:
        async with client:
            print("✅ Connected to HTTP server!")
            
            # 🧪 TEST 1: Basic ping
            result1 = await client.call_tool("ping", {"message": "HTTP Test"})
            print(f"📥 Response 1: {result1.data}")
            
            # 🧪 TEST 2: Another ping (persistent state)
            result2 = await client.call_tool("ping", {"message": "Second test"})
            print(f"📥 Response 2: {result2.data}")
            
            # 🧪 TEST 3: View statistics
            stats = await client.call_tool("get_stats", {})
            print(f"📊 Stats: {stats.data}")
            
        print("✅ Disconnected! (Server continues running)")
        
    except Exception as e:
        print(f"❌ Connection error: {e}")
        print("💡 Check if HTTP server is running:")
        print("   uv run python src/servers/ping_pong/fastmcp/server_fastmcp_http_min.py")

if __name__ == "__main__":
    asyncio.run(main()) 