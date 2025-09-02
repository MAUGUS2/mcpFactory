#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════════════
                              DIDACTIC MCP HTTP CLIENT
                           Complete HTTP communication demonstration
═══════════════════════════════════════════════════════════════════════════════

This client demonstrates:
• HTTP connection to independent server
• JSON-RPC communication via HTTP requests
• Testing multiple tools
• Detailed logs for learning

USAGE:
1. Terminal 1: uv run python src/servers/ping_pong/server_pong_http.py
2. Terminal 2: uv run python src/clients/ping_pong/client_ping_http.py
"""

import asyncio
import logging
import httpx
import json
from datetime import datetime

# ═══════════════════════════════════════════════════════════════════════════════
#                              CONFIGURAÇÃO
# ═══════════════════════════════════════════════════════════════════════════════

logging.basicConfig(
    level=logging.INFO,
    format='👤 [HTTP_CLIENT] %(asctime)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# ═══════════════════════════════════════════════════════════════════════════════
#                           CLIENTE HTTP DIDÁTICO
# ═══════════════════════════════════════════════════════════════════════════════

async def test_server_status(client: httpx.AsyncClient) -> dict:
    """🏠 Testa status geral do servidor"""
    logger.info("📤 Testing server connectivity...")
    
    try:
        response = await client.get("http://localhost:8080")
        status = response.json()
        
        logger.info(f"📥 Server: {status['server']} | Ping count: {status['ping_count']} | Endpoints: {len(status['endpoints'])}")
        
        return status
        
    except httpx.ConnectError:
        logger.error("❌ HTTP Server not running!")
        logger.error("💡 Start server first: uv run python src/servers/ping_pong/server_pong_http.py")
        raise

async def test_list_tools(client: httpx.AsyncClient) -> list:
    """📋 Lists available tools via MCP"""
    logger.info("📤 Requesting tools list via MCP...")
    
    response = await client.post("http://localhost:8080/mcp/tools/list")
    data = response.json()
    
    logger.info(f"📥 Status: {response.status_code} | JSON-RPC: {data['jsonrpc']}")
    logger.info(f"📥 JSON Response: {json.dumps(data, indent=2)}")
    
    tools = data["result"]["tools"]
    logger.info(f"🛠️ Found {len(tools)} tools:")
    
    for i, tool in enumerate(tools, 1):
        logger.info(f"   {i}. {tool['name']} - {tool['description']}")
    
    return tools

async def test_ping_tool(client: httpx.AsyncClient, message: str) -> str:
    """🏓 Tests ping tool via MCP JSON-RPC"""
    logger.info(f"📤 PING via MCP: '{message}'")
    
    # Estrutura JSON-RPC padrão
    ping_request = {
        "jsonrpc": "2.0",
        "method": "tools/call",
        "id": f"ping-{datetime.now().microsecond}",
        "params": {
            "name": "ping",
            "arguments": {"message": message}
        }
    }
    
    logger.info(f"📤 JSON Request: {json.dumps(ping_request, indent=2)}")
    
    response = await client.post("http://localhost:8080/mcp/tools/call", json=ping_request)
    data = response.json()
    
    logger.info(f"📥 Status: {response.status_code}")
    logger.info(f"📥 JSON Response: {json.dumps(data, indent=2)}")
    
    result = data["result"]["content"][0]["text"]
    logger.info(f"📥 PONG received: '{result}'")
    
    return result

async def test_direct_ping(client: httpx.AsyncClient, message: str) -> str:
    """🏓 Tests direct ping endpoint (non-MCP)"""
    logger.info(f"📤 Direct PING (non-MCP): '{message}'")
    
    ping_data = {"message": message}
    response = await client.post("http://localhost:8080/ping", json=ping_data)
    data = response.json()
    
    logger.info(f"📤 Direct Request: {json.dumps(ping_data, indent=2)}")
    logger.info(f"📥 Direct Response: {json.dumps(data, indent=2)}")
    
    return data["pong"]

async def main():
    """
    🌐 FUNÇÃO PRINCIPAL - CLIENTE HTTP DIDÁTICO
    
    Demonstrates complete HTTP communication with MCP server:
    • Server status testing
    • Tool listing via MCP
    • MCP calls via JSON-RPC
    • Direct HTTP endpoints
    """
    logger.info("---")
    logger.info("🌐 HTTP CLIENT STARTING...")
    logger.info("🎯 Goal: Demonstrate HTTP + MCP communication")
    logger.info("🔗 Server: http://localhost:8080")
    logger.info("📡 Protocol: HTTP + JSON-RPC")
    logger.info("---")
    
    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            # 1️⃣ Testar status do servidor
            logger.info("1️⃣ PHASE 1: Testing connectivity...")
            status = await test_server_status(client)
            logger.info("---")
            
            await asyncio.sleep(1)
            
            # 2️⃣ Listar ferramentas MCP
            logger.info("2️⃣ PHASE 2: Discovering MCP tools...")
            tools = await test_list_tools(client)
            logger.info("---")
            
            await asyncio.sleep(1)
            
            # 3️⃣ Testar ferramenta ping via MCP
            logger.info("3️⃣ PHASE 3: Testing MCP communication...")
            for i in range(3):
                result = await test_ping_tool(client, f"HTTP Client #{i+1}")
                logger.info("---")
                await asyncio.sleep(0.5)
            
            await asyncio.sleep(1)
            
            # 4️⃣ Testar endpoint direto
            logger.info("4️⃣ PHASE 4: Testing direct HTTP endpoint...")
            direct_result = await test_direct_ping(client, "HTTP direct")
            logger.info("---")
            
            # ✅ Estatísticas finais
            logger.info("✅ HTTP TEST COMPLETED SUCCESSFULLY!")
            logger.info(f"🛠️ Tools tested: {len(tools)}")
            logger.info(f"🏓 PINGs sent: 4 (3 MCP + 1 direct)")
            logger.info("🎯 HTTP + MCP communication working perfectly!")
            logger.info("---")
            
        except httpx.ConnectError:
            logger.error("❌ FAILED: Cannot connect to server!")
            logger.error("💡 Check if HTTP server is running:")
            logger.error("   uv run python src/servers/ping_pong/server_pong_http.py")
        except Exception as e:
            logger.error(f"❌ UNEXPECTED ERROR: {e}")
        finally:
            logger.info("🔌 HTTP Client finished")

if __name__ == "__main__":
    asyncio.run(main()) 