#!/usr/bin/env python3
"""
Ultra Minimal MCP HTTP Server
Absolutely essential - no type hints.
"""

import asyncio
from fastapi import FastAPI
import uvicorn

app = FastAPI()
ping_count = 0

print("🌐 [HTTP] Starting minimal HTTP server on port 8080...")
print("🎯 [HTTP] Ready for independent testing!")

@app.get("/")
def root():
    print(f"📊 [HTTP] Status request - ping_count: {ping_count}")
    return {"server": "pong-http-ultra-min", "ping_count": ping_count}

@app.post("/mcp/tools/list")
def list_tools():
    print("📋 [HTTP] Client requested tools list")
    return {
        "jsonrpc": "2.0",
        "result": {
            "tools": [
                {
                    "name": "ping",
                    "description": "Responds PONG",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "message": {"type": "string", "default": "PING"}
                        }
                    }
                }
            ]
        }
    }

@app.post("/mcp/tools/call")
def call_tool(request: dict):
    global ping_count
    
    params = request.get("params", {})
    name = params.get("name", "")
    arguments = params.get("arguments", {})
    
    if name == "ping":
        ping_count += 1
        message = arguments.get('message', 'PING')
        response = f"PONG #{ping_count}: {message}"
        
        print(f"🏓 [HTTP] PING #{ping_count} received: '{message}'")
        print(f"📤 [HTTP] PONG sent: '{response}'")
        
        return {
            "jsonrpc": "2.0",
            "result": {
                "content": [{"type": "text", "text": response}]
            }
        }
    
    return {
        "jsonrpc": "2.0",
        "error": {"code": -32601, "message": "Unknown tool"}
    }

async def main():
    print("🚀 [HTTP] Server starting on http://127.0.0.1:8080")
    config = uvicorn.Config(app, host="127.0.0.1", port=8080, log_level="warning")
    server = uvicorn.Server(config)
    await server.serve()

if __name__ == "__main__":
    asyncio.run(main()) 