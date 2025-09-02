#!/usr/bin/env python3
"""
🏓 STDIO PING CLIENT - MINIMAL

STDIO client that AUTOMATICALLY STARTS the server.
Perfect for understanding basic STDIO flow.

USAGE:
uv run python src/clients/ping_pong/client_ping_stdio_min.py

STDIO Flow: Client starts → Server runs → Communication → Server exits
"""

import asyncio
import sys
import os
import logging

# MCP Imports
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

# ═══════════════════════════════════════════════════════════════════════════════
#                              CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════

logging.basicConfig(
    level=logging.INFO,
    format='👤 [STDIO_CLIENT] %(asctime)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

def extract_text_from_result(call_result):
    """Extract text from MCP CallToolResult"""
    if not call_result.content or len(call_result.content) == 0:
        return "❌ Empty result"
    
    first_content = call_result.content[0]
    if hasattr(first_content, 'text'):
        return first_content.text
    else:
        return f"❌ Unsupported type: {type(first_content)}"

# ═══════════════════════════════════════════════════════════════════════════════
#                         MINIMAL STDIO CLIENT
# ═══════════════════════════════════════════════════════════════════════════════

async def main():
    """⚡ Minimal STDIO client that automatically starts server"""
    
    logger.info("=" * 50)
    logger.info("⚡ MINIMAL STDIO CLIENT STARTING...")
    logger.info("🎯 STDIO: Client starts → Server → Communication")
    logger.info("=" * 50)
    
    logger.info("🚀 Starting server via STDIO...")
    logger.info("💡 STDIO always creates NEW server process")
    
    # Server configuration (starts new process)
    server_params = StdioServerParameters(
        command="python",
        args=["-m", "src.servers.ping_pong.server_pong_stdio"],
        cwd=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    )
    
    try:
        # Connect to server
        async with stdio_client(server_params) as (read, write):
            logger.info("✅ Server started and connected!")
            
            async with ClientSession(read, write) as session:
                # Initialize MCP session
                await session.initialize()
                logger.info("🤝 MCP handshake completed!")
                
                # ─────────────────────────────────────────────────────────
                # 🏓 PING-PONG TEST
                # ─────────────────────────────────────────────────────────
                logger.info("-" * 30)
                logger.info("🏓 TESTING PING-PONG...")
                
                # Simple ping
                logger.info("📤 Sending: ping")
                call_result = await session.call_tool("ping", {"message": "Minimal Client"})
                pong_response = extract_text_from_result(call_result)
                logger.info(f"📥 Received: {pong_response}")
                
    except Exception as e:
        logger.error(f"❌ ERROR: {e}")
        raise
    
    logger.info("=" * 50)
    logger.info("🎉 STDIO TEST COMPLETED!")
    logger.info("💡 Server was automatically terminated")
    logger.info("=" * 50)

if __name__ == "__main__":
    asyncio.run(main()) 