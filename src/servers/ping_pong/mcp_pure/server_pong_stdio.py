#!/usr/bin/env python3
"""
🔌 STDIO PONG SERVER - MCP Didactic Demonstration

STDIO server that demonstrates:
- Transport via stdin/stdout (parent/child process)
- Client controls server lifecycle
- Communication via OS streams
- Automatic and transparent setup

Goal: Compare with HTTP and understand transport differences
"""

import asyncio
import logging
from datetime import datetime
from mcp.server import Server
from mcp.types import Tool, TextContent
from typing import Any

# ═══════════════════════════════════════════════════════════════════════════════
#                              STDIO CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════

logging.basicConfig(
    level=logging.INFO,
    format='🖥️ [STDIO_SERVER] %(asctime)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# ═══════════════════════════════════════════════════════════════════════════════
#                           MCP STDIO SERVER
# ═══════════════════════════════════════════════════════════════════════════════

# 🏗️ Create MCP server for STDIO transport
app = Server("server-pong-stdio")
ping_count = 0  # Global ping counter

# ═══════════════════════════════════════════════════════════════════════════════
#                       TOOL DEFINITIONS (COMMON)
# ═══════════════════════════════════════════════════════════════════════════════

@app.list_tools()
async def list_tools() -> list[Tool]:
    """
    📋 STDIO: TOOL LISTING
    
    In STDIO transport, this function is called when the MCP client 
    sends a JSON-RPC message via stdin requesting available tools.
    """
    logger.info("📋 STDIO client asked: What tools do you have?")
    logger.info("📤 Returning tools via stdout")
    
    return [
        Tool(
            name="ping",
            description="🏓 Send PING via STDIO and receive PONG",
            inputSchema={
                "type": "object",
                "properties": {
                    "message": {
                        "type": "string", 
                        "description": "Ping message via STDIO",
                        "default": "PING STDIO"
                    }
                },
                "required": []  # message is optional
            }
        ),
        Tool(
            name="get_transport_info",
            description="📊 Information about STDIO transport",
            inputSchema={
                "type": "object", 
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_stats",
            description="📈 STDIO server statistics",
            inputSchema={
                "type": "object", 
                "properties": {},
                "required": []
            }
        )
    ]

# ═══════════════════════════════════════════════════════════════════════════════
#                       TOOL EXECUTION (COMMON)
# ═══════════════════════════════════════════════════════════════════════════════

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """
    🛠️  STDIO: TOOL EXECUTION
    
    In STDIO transport, this function is called when the client sends
    a JSON-RPC message via stdin to execute a tool.
    The response is sent via stdout.
    """
    global ping_count
    
    logger.info(f"🛠️  [STDIO] Executing tool: '{name}'")
    logger.info(f"🛠️  [STDIO] Arguments: {arguments}")
    
    # 🎯 Tool routing
    if name == "ping":
        ping_count += 1
        message = arguments.get('message', 'PING STDIO')
        
        logger.info(f"🏓 STDIO PING #{ping_count}: '{message}'")
        logger.info("🔄 Processing via STDIO...")
        
        # Simulate processing
        await asyncio.sleep(0.1)
        
        response = f"🔌 STDIO PONG #{ping_count}! Via stdin/stdout for: '{message}'"
        logger.info(f"📤 STDIO PONG sent via stdout")
        
        return [TextContent(type="text", text=response)]
    
    elif name == "get_transport_info":
        logger.info("📊 Client requested STDIO transport information")
        
        info = f"""🔌 STDIO TRANSPORT ACTIVE:
⏰ Time: {datetime.now().strftime('%H:%M:%S')}
📡 Communication: stdin/stdout streams
🔗 Process: Client controls server (parent/child)
👥 Concurrency: 1 client at a time
⚙️  Setup: Automatic (client starts server)
📝 Logs: Mixed (client + server)
🎯 Ideal for: Fast local development
✅ Status: Active and working!"""
        
        return [TextContent(type="text", text=info)]
    
    elif name == "get_stats":
        logger.info("📈 Client requested server statistics")
        
        stats = f"""📈 STDIO SERVER STATISTICS:
⏰ Server started: {datetime.now().strftime('%H:%M:%S')}
🏓 PINGs processed: {ping_count}
🔌 Transport: STDIO (stdin/stdout)
📡 Protocol: JSON-RPC 2.0 via streams
🛠️  Tools: 3 (ping, get_transport_info, get_stats)
✅ Status: Working perfectly!"""
        
        return [TextContent(type="text", text=stats)]
    
    else:
        error_msg = f"❌ Unknown STDIO tool: {name}"
        logger.warning(f"[STDIO] {error_msg}")
        return [TextContent(type="text", text=f"❌ STDIO server only knows: ping, get_transport_info, get_stats")]

# ═══════════════════════════════════════════════════════════════════════════════
#                           STDIO MAIN FUNCTION
# ═══════════════════════════════════════════════════════════════════════════════

async def main():
    """
    🔌 MAIN FUNCTION - STDIO TRANSPORT
    
    STDIO CHARACTERISTICS:
    • Client starts server as subprocess
    • Communication via stdin/stdout (system pipes)
    • JSON-RPC 2.0 travels through streams
    • Server terminates when client disconnects
    • Automatic and transparent setup
    """
    logger.info("=" * 60)
    logger.info("🔌 STDIO PONG SERVER STARTING...")
    logger.info("🎯 Transport: stdin/stdout (parent/child process)")
    logger.info("🔗 Client controls server lifecycle")
    logger.info("📡 Protocol: JSON-RPC 2.0 via streams")
    logger.info("🛠️  Tools: 3 (ping, get_transport_info, get_stats)")
    logger.info("=" * 60)
    
    logger.info("🔌 CONFIGURING STDIO TRANSPORT...")
    logger.info("   📡 Protocol: JSON-RPC 2.0 via streams")
    logger.info("   🔗 Communication: stdin (input) / stdout (output)")
    logger.info("   ⚙️  Management: Client controls process")
    logger.info("   👥 Concurrency: 1 client per server")
    
    try:
        logger.info("🚀 [STDIO] Importing stdio transport...")
        from mcp.server.stdio import stdio_server
        
        logger.info("🔄 [STDIO] Waiting for client connection...")
        logger.info("🔄 [STDIO] Client will connect automatically via subprocess")
        
        # 🔗 This line blocks until client connects via stdin/stdout
        async with stdio_server() as (read_stream, write_stream):
            logger.info("✅ [STDIO] CLIENT CONNECTED!")
            logger.info("📡 [STDIO] Streams configured - communication active")
            logger.info("🏓 [STDIO] Ready for PING-PONG via streams!")
            logger.info("-" * 40)
            
            # 🔄 This line blocks processing JSON-RPC messages
            await app.run(
                read_stream,
                write_stream,
                app.create_initialization_options()
            )
            
    except KeyboardInterrupt:
        logger.info("🛑 [STDIO] Server interrupted by user (Ctrl+C)")
    except Exception as e:
        logger.error(f"❌ [STDIO] ERROR: {e}")
    finally:
        logger.info("-" * 40)
        logger.info(f"📊 [STDIO] FINAL STATISTICS:")
        logger.info(f"   🏓 Total PINGs processed: {ping_count}")
        logger.info("🔌 [STDIO] Server terminated")

if __name__ == "__main__":
    asyncio.run(main()) 