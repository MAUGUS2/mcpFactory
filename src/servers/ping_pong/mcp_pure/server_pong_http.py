#!/usr/bin/env python3
"""
�� SERVER PONG HTTP - Demonstração Didática MCP

HTTP server that demonstrates:
- Transport via HTTP requests/responses (independent server)
- Server controls its own lifecycle
- Communication via standard HTTP protocol
- Manual setup but supports multiple clients

Goal: Compare with STDIO and understand transport differences
"""

import asyncio
import json
import logging
from datetime import datetime
from mcp.server import Server
from mcp.types import Tool, TextContent
from typing import Any

# 🌐 IMPORTAÇÕES HTTP (dependem de FastAPI)
try:
    from fastapi import FastAPI
    from fastapi.middleware.cors import CORSMiddleware
    import uvicorn
    HTTP_AVAILABLE = True
except ImportError:
    HTTP_AVAILABLE = False
    print("❌ FastAPI não instalado! Para HTTP: pip install fastapi uvicorn")

# ═══════════════════════════════════════════════════════════════════════════════
#                              HTTP CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════

logging.basicConfig(
    level=logging.INFO,
    format='🖥️ [HTTP_SERVER] %(asctime)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# ═══════════════════════════════════════════════════════════════════════════════
#                           MCP HTTP SERVER
# ═══════════════════════════════════════════════════════════════════════════════

# 🏗️ Create MCP server for HTTP transport (without using MCP SDK directly)
ping_count = 0  # Global ping counter
clients_connected = 0  # HTTP clients counter

# ═══════════════════════════════════════════════════════════════════════════════
#                       TOOL DEFINITIONS (COMMON)
# ═══════════════════════════════════════════════════════════════════════════════

def get_tools_definition() -> list[dict]:
    """
    📋 HTTP: DEFINIÇÃO DE FERRAMENTAS
    
    No transporte HTTP, as ferramentas são expostas via endpoints HTTP.
    Esta função retorna a mesma estrutura de ferramentas do STDIO.
    """
    logger.info("📤 Defining HTTP tools...")
    
    return [
        {
            "name": "ping",
            "description": "🏓 Send PING via HTTP and receive PONG",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "message": {
                        "type": "string", 
                        "description": "Ping message via HTTP",
                        "default": "PING HTTP"
                    }
                },
                "required": []  # message é opcional
            }
        },
        {
            "name": "get_transport_info",
            "description": "📊 Informações sobre o transporte HTTP",
            "inputSchema": {
                "type": "object", 
                "properties": {},
                "required": []
            }
        },
        {
            "name": "get_stats",
            "description": "📈 HTTP server statistics",
            "inputSchema": {
                "type": "object", 
                "properties": {},
                "required": []
            }
        }
    ]

# ═══════════════════════════════════════════════════════════════════════════════
#                       EXECUÇÃO DE FERRAMENTAS (COMUM)
# ═══════════════════════════════════════════════════════════════════════════════

def execute_tool(name: str, arguments: dict) -> dict:
    """
    🛠️  HTTP: EXECUÇÃO DE FERRAMENTAS
    
    No transporte HTTP, esta função é chamada quando o cliente envia
    uma requisição HTTP POST para executar uma ferramenta.
    A resposta é enviada via HTTP response.
    """
    global ping_count
    
    logger.info(f"🛠️  [HTTP] Executing tool: '{name}'")
    logger.info(f"🛠️  [HTTP] Arguments: {arguments}")
    
    # 🎯 Roteamento das ferramentas
    if name == "ping":
        ping_count += 1
        message = arguments.get('message', 'PING HTTP')
        
        logger.info(f"🏓 HTTP PING #{ping_count}: '{message}'")
        logger.info("🔄 Processing via HTTP...")
        
        response = f"🌐 HTTP PONG #{ping_count}! Via HTTP requests for: '{message}'"
        logger.info(f"📤 HTTP PONG sent via response")
        
        return {
            "type": "text",
            "text": response
        }
    
    elif name == "get_transport_info":
        logger.info("📊 Client requested HTTP transport information")
        
        info = f"""🌐 HTTP TRANSPORT ACTIVE:
⏰ Time: {datetime.now().strftime('%H:%M:%S')}
📡 Communication: HTTP requests/responses
🔗 Process: Independent server (port 8080)
👥 Concurrency: Multiple simultaneous clients
⚙️  Setup: Manual (server must be running)
📝 Logs: Separated (client and server independent)
🎯 Ideal for: Production and multiple clients
✅ Status: Active and working!"""
        
        return {
            "type": "text",
            "text": info
        }
    
    elif name == "get_stats":
        logger.info("📈 Client requested server statistics")
        
        stats = f"""📈 HTTP SERVER STATISTICS:
⏰ Server started: {datetime.now().strftime('%H:%M:%S')}
🏓 PINGs processed: {ping_count}
🌐 Transport: HTTP (requests/responses)
📡 Protocol: HTTP + JSON-RPC
👥 Clients connected: {clients_connected}
🛠️  Tools: 3 (ping, get_transport_info, get_stats)
✅ Status: Working perfectly!"""
        
        return {
            "type": "text",
            "text": stats
        }
    
    else:
        error_msg = f"❌ Unknown HTTP tool: {name}"
        logger.warning(f"[HTTP] {error_msg}")
        return {
            "type": "text",
            "text": f"❌ HTTP Server only knows: ping, get_transport_info, get_stats"
        }

# ═══════════════════════════════════════════════════════════════════════════════
#                           APLICAÇÃO HTTP (FastAPI)
# ═══════════════════════════════════════════════════════════════════════════════

def create_http_app() -> FastAPI:
    """🌐 Criar aplicação FastAPI para HTTP"""
    
    if not HTTP_AVAILABLE:
        raise ImportError("FastAPI não disponível!")
    
    # 🏗️ Criar aplicação FastAPI
    app = FastAPI(
        title="MCP Server Pong HTTP",
        description="Servidor didático demonstrando transporte HTTP",
        version="1.0.0"
    )
    
    # 🔐 Configurar CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # 🏠 Endpoint raiz (status do servidor)
    @app.get("/")
    async def root():
        """
        🏠 HTTP: ENDPOINT RAIZ (GET /)
        
        Endpoint de status. Não é MCP, mas útil para verificar servidor.
        """
        logger.info("📥 [HTTP] Client accessed root endpoint")
        
        return {
            "server": "MCP Server Pong HTTP",
            "transport": "HTTP",
            "status": "ativo",
            "ping_count": ping_count,
            "clients_connected": clients_connected,
            "endpoints": {
                "tools_list": "POST /mcp/tools/list",
                "tool_call": "POST /mcp/tools/call", 
                "ping_direct": "POST /ping"
            },
            "time": datetime.now().isoformat()
        }
    
    # 📋 Endpoint MCP para listar ferramentas
    @app.post("/mcp/tools/list")
    async def http_list_tools():
        """
        📋 HTTP: LISTAGEM DE FERRAMENTAS (POST /mcp/tools/list)
        
        Equivalente ao list_tools() do STDIO, mas via HTTP POST.
        """
        logger.info("📥 [HTTP] Client requested tools list via POST")
        
        tools = get_tools_definition()
        response = {
            "jsonrpc": "2.0",
            "id": "tools-list",
            "result": {
                "tools": tools
            }
        }
        
        logger.info(f"📤 [HTTP] Returning {len(tools)} tools via JSON")
        return response
    
    # 🛠️ Endpoint MCP para executar ferramentas
    @app.post("/mcp/tools/call")
    async def http_call_tool(request: dict):
        """
        🛠️  HTTP: EXECUÇÃO DE FERRAMENTAS (POST /mcp/tools/call)
        
        Equivalente ao call_tool() do STDIO, mas via HTTP POST.
        """
        logger.info("📥 [HTTP] Tool execution request received")
        logger.info(f"📥 [HTTP] Payload: {json.dumps(request, indent=2)}")
        
        try:
            # 📝 Extrair parâmetros JSON-RPC
            params = request.get("params", {})
            tool_name = params.get("name", "")
            arguments = params.get("arguments", {})
            request_id = request.get("id", "unknown")
            
            logger.info(f"🛠️  [HTTP] Executing tool: '{tool_name}' | Args: {arguments}")
            
            # 🎯 Executar ferramenta (mesma lógica do STDIO)
            result = execute_tool(tool_name, arguments)
            
            # 📤 Resposta JSON-RPC
            response = {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "content": [result]
                }
            }
            
            logger.info(f"📤 [HTTP] Tool executed successfully | Response: {json.dumps(response, indent=2)}")
            return response
            
        except Exception as e:
            error_response = {
                "jsonrpc": "2.0",
                "id": request.get("id", "unknown"),
                "error": {
                    "code": -32603,
                    "message": f"Erro interno: {str(e)}"
                }
            }
            logger.error(f"❌ [HTTP] ERROR: {e}")
            return error_response
    
    # 🏓 Endpoint direto para ping (não-MCP, demonstração)
    @app.post("/ping")
    async def direct_ping(data: dict):
        """
        🏓 HTTP: PING DIRETO (POST /ping)
        
        Endpoint HTTP normal (não-MCP) para demonstrar diferença.
        """
        logger.info("📥 [HTTP] Direct PING (non-MCP) received")
        logger.info(f"📥 [HTTP] Data: {json.dumps(data, indent=2)}")
        
        message = data.get("message", "PING direto")
        result = execute_tool("ping", {"message": message})
        
        return {
            "pong": result["text"],
            "transport": "HTTP direto",
            "timestamp": datetime.now().isoformat()
        }
    
    return app

# ═══════════════════════════════════════════════════════════════════════════════
#                           FUNÇÃO PRINCIPAL HTTP
# ═══════════════════════════════════════════════════════════════════════════════

async def main():
    """
    🌐 FUNÇÃO PRINCIPAL - TRANSPORTE HTTP
    
    CARACTERÍSTICAS HTTP:
    • Servidor roda independentemente na porta 8080
    • Cliente conecta via requisições HTTP
    • JSON-RPC 2.0 trafega via HTTP POST
    • Múltiplos clientes podem conectar simultaneamente
    • Setup manual obrigatório
    """
    global clients_connected
    
    if not HTTP_AVAILABLE:
        logger.error("❌ [HTTP] FastAPI não disponível!")
        return
    
    logger.info("---")
    logger.info("🌐 HTTP PONG SERVER STARTING...")
    logger.info("🎯 Transport: HTTP requests/responses (independent server)")
    logger.info("🔗 Server controls its own lifecycle")
    logger.info("📡 Protocol: HTTP + JSON-RPC")
    logger.info("🛠️  Tools: 3 (ping, get_transport_info, get_stats)")
    logger.info("---")
    
    logger.info("🌐 CONFIGURING HTTP TRANSPORT...")
    logger.info("   📡 Protocol: HTTP + JSON-RPC")
    logger.info("   🔗 Communication: HTTP requests/responses") 
    logger.info("   ⚙️  Management: Independent server")
    logger.info("   👥 Concurrency: Multiple simultaneous clients")
    logger.info("   🌍 Port: 8080")
    
    try:
        # 🏗️ Criar aplicação FastAPI
        app = create_http_app()
        
        logger.info("🚀 [HTTP] Configuring uvicorn server...")
        logger.info("🌍 [HTTP] Address: http://localhost:8080")
        logger.info("📡 [HTTP] MCP endpoints: /mcp/tools/list, /mcp/tools/call")
        logger.info("🏓 [HTTP] Direct ping: POST /ping")
        logger.info("✅ [HTTP] HTTP Server started!")
        logger.info("🔄 [HTTP] Waiting for HTTP requests...")
        logger.info("---")
        
        # Simular cliente conectado
        clients_connected = 1
        
        # 🔄 Esta linha bloqueia servindo HTTP
        config = uvicorn.Config(
            app=app,
            host="127.0.0.1",
            port=8080,
            log_level="warning"  # Reduzir logs uvicorn
        )
        server = uvicorn.Server(config)
        await server.serve()
        
    except KeyboardInterrupt:
        logger.info("🛑 [HTTP] Server interrupted by user (Ctrl+C)")
    except Exception as e:
        logger.error(f"❌ [HTTP] ERROR: {e}")
    finally:
        logger.info("---")
        logger.info(f"📊 [HTTP] FINAL STATISTICS:")
        logger.info(f"   🏓 Total PINGs processed: {ping_count}")
        logger.info("🌐 [HTTP] Server finished")

if __name__ == "__main__":
    asyncio.run(main()) 