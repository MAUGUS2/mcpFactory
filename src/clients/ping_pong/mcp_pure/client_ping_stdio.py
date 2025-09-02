#!/usr/bin/env python3
"""
🏓 CLIENT PING - Minimalist MCP Demonstration

Ultra-simple client that:
- Connects to server_pong
- Sends some PINGs
- Shows PONG responses
- Clear logs to understand communication

Goal: See MCP communication in practice!
"""

import asyncio
import sys
import os
import logging

# Imports MCP
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

# ═══════════════════════════════════════════════════════════════════════════════
#                              CONFIGURAÇÃO
# ═══════════════════════════════════════════════════════════════════════════════

logging.basicConfig(
    level=logging.INFO,
    format='👤 [STDIO_CLIENT] %(asctime)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# Adicionar src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

def extract_text_from_result(call_result):
    """Extrai texto do resultado MCP"""
    if not call_result.content or len(call_result.content) == 0:
        return "❌ Resultado vazio"
    
    first_content = call_result.content[0]
    if hasattr(first_content, 'text'):
        return first_content.text
    else:
        return f"❌ Tipo não suportado: {type(first_content)}"

# ═══════════════════════════════════════════════════════════════════════════════
#                              CLIENTE PING
# ═══════════════════════════════════════════════════════════════════════════════

async def main():
    """🏓 PING Client - Minimalist demonstration"""
    
    logger.info("---")
    logger.info("🏓 PING CLIENT STARTING...")
    logger.info("🎯 Function: Send PINGs and receive PONGs")
    logger.info("🔗 Connecting to server_pong...")
    logger.info("---")
    
    # Configuração do servidor
    server_params = StdioServerParameters(
        command="python",
        args=["-m", "src.servers.ping_pong.server_pong_stdio"],
        cwd=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    )
    
    logger.info(f"📂 Directory: {server_params.cwd}")
    logger.info(f"🚀 Command: {server_params.command} {' '.join(server_params.args)}")
    
    try:
        # Conectar ao servidor
        async with stdio_client(server_params) as (read, write):
            logger.info("🔗 Connection established with server!")
            
            async with ClientSession(read, write) as session:
                # Inicializar sessão MCP
                await session.initialize()
                logger.info("🤝 MCP Handshake completed!")
                
                # ─────────────────────────────────────────────────────────
                # 📋 DESCOBRIR FERRAMENTAS
                # ─────────────────────────────────────────────────────────
                logger.info("---")
                logger.info("🔍 DISCOVERING TOOLS...")
                
                tools_result = await session.list_tools()
                tools = tools_result.tools
                
                logger.info(f"📋 Server has {len(tools)} tool(s):")
                for i, tool in enumerate(tools, 1):
                    logger.info(f"   {i}. {tool.name} - {tool.description}")
                
                # ─────────────────────────────────────────────────────────
                # 🏓 PING-PONG SESSION!
                # ─────────────────────────────────────────────────────────
                logger.info("---")
                logger.info("🏓 STARTING PING-PONG SESSION!")
                
                ping_messages = [
                    "PING básico",
                    "PING com amor 💖",
                    "PING teste",
                    "PING final"
                ]
                
                for i, ping_msg in enumerate(ping_messages, 1):
                    logger.info(f"📤 SENDING PING #{i}: '{ping_msg}'")
                    
                    try:
                        # Enviar PING
                        call_result = await session.call_tool("ping", {"message": ping_msg})
                        
                        # Receber PONG
                        pong_response = extract_text_from_result(call_result)
                        logger.info(f"📨 RECEIVED PONG #{i}: '{pong_response}'")
                        
                        # Pausa dramática entre pings
                        if i < len(ping_messages):
                            logger.info("⏳ Waiting 1 second...")
                            await asyncio.sleep(1)
                        
                    except Exception as e:
                        logger.error(f"❌ ERROR in PING #{i}: {e}")
                
                # ─────────────────────────────────────────────────────────
                # 🎯 ERROR TEST
                # ─────────────────────────────────────────────────────────
                logger.info("---")
                logger.info("❌ TESTING NON-EXISTENT TOOL...")
                
                try:
                    call_result = await session.call_tool("fake_tool", {})
                    error_response = extract_text_from_result(call_result)
                    logger.info(f"📨 Error response: '{error_response}'")
                except Exception as e:
                    logger.info(f"✅ Error captured correctly: {e}")
                
    except Exception as e:
        logger.error(f"❌ FATAL ERROR: {e}")
        raise
    
    # ─────────────────────────────────────────────────────────────────────────
    # 🎉 CONCLUSION
    # ─────────────────────────────────────────────────────────────────────────
    logger.info("---")
    logger.info("🎉 PING-PONG SESSION COMPLETED!")
    logger.info("📚 You saw pure MCP communication in action!")
    logger.info("🏓 PING Client finished!")
    logger.info("---")

if __name__ == "__main__":
    asyncio.run(main()) 