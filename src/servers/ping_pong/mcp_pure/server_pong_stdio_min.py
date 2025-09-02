#!/usr/bin/env python3
"""
Ultra Minimal MCP STDIO Server
Absolutely essential - no type hints.
"""

import asyncio
from mcp.server import Server
from mcp.types import Tool, TextContent

app = Server("pong-ultra-min")
ping_count = 0

@app.list_tools()
async def list_tools():
    return [
        Tool(
            name="ping",
            description="Responds PONG",
            inputSchema={
                "type": "object",
                "properties": {
                    "message": {"type": "string", "default": "PING"}
                }
            }
        )
    ]

@app.call_tool()
async def call_tool(name, arguments):
    global ping_count
    
    if name == "ping":
        ping_count += 1
        message = arguments.get('message', 'PING')
        response = f"PONG #{ping_count}: {message}"
        return [TextContent(type="text", text=response)]
    
    return [TextContent(type="text", text="Unknown tool")]

async def main():
    from mcp.server.stdio import stdio_server
    
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main()) 