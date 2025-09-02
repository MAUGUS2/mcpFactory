#!/usr/bin/env python3
"""
Minimal MCP HTTP Client
Connects to HTTP server and tests ping tool.
"""

import asyncio
import httpx

async def main():
    print("👤 Minimal HTTP Client - Testing server on port 8080")
    
    async with httpx.AsyncClient() as client:
        try:
            # Test if server is running
            response = await client.get("http://localhost:8080")
            print(f"✅ Server active: {response.json()['server']}")
            
            # List tools
            tools_response = await client.post("http://localhost:8080/mcp/tools/list")
            tools = tools_response.json()["result"]["tools"]
            print(f"🛠️ Tools: {len(tools)}")
            
            # Test ping
            ping_data = {
                "jsonrpc": "2.0",
                "method": "tools/call",
                "id": 1,
                "params": {
                    "name": "ping",
                    "arguments": {"message": "HTTP Client"}
                }
            }
            
            ping_response = await client.post("http://localhost:8080/mcp/tools/call", json=ping_data)
            result = ping_response.json()["result"]["content"][0]["text"]
            print(f"🏓 Result: {result}")
            
        except httpx.ConnectError:
            print("❌ ERROR: HTTP server is not running!")
            print("💡 Start the server first:")
            print("   uv run python src/servers/ping_pong/server_pong_http_min.py")

if __name__ == "__main__":
    asyncio.run(main()) 