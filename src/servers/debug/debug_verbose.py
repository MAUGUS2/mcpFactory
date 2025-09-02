#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════════════
                    SERVIDOR MCP COM LOGS SUPER DETALHADOS
                         Para debugging e aprendizado
═══════════════════════════════════════════════════════════════════════════════
"""

import json
import sys
import asyncio
import logging
from datetime import datetime

from mcp.server import Server
from mcp.types import Tool, TextContent
from typing import Any

# ═══════════════════════════════════════════════════════════════════════════════
#                            LOGGING SUPER DETALHADO
# ═══════════════════════════════════════════════════════════════════════════════

# Configurar logging para arquivo E terminal
log_formatter = logging.Formatter(
    '%(asctime)s - [SERVIDOR] - %(levelname)s - %(message)s'
)

# Handler para arquivo
file_handler = logging.FileHandler('mcp_server_detailed.log')
file_handler.setFormatter(log_formatter)
file_handler.setLevel(logging.DEBUG)

# Handler para terminal
console_handler = logging.StreamHandler()
console_handler.setFormatter(log_formatter)
console_handler.setLevel(logging.INFO)

# Configurar logger principal
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# ═══════════════════════════════════════════════════════════════════════════════
#                                SERVIDOR MCP
# ═══════════════════════════════════════════════════════════════════════════════

app = Server("debug-verbose-server")
tasks = []

class ServerMonitor:
    """Monitor para capturar TODA atividade do servidor"""
    
    def __init__(self):
        self.connection_count = 0
        self.request_count = 0
        
    def log_connection(self):
        self.connection_count += 1
        logger.info(f"🔗 NOVA CONEXÃO #{self.connection_count}")
        
    def log_request(self, request_type, data=None):
        self.request_count += 1
        logger.info(f"📨 REQUEST #{self.request_count}: {request_type}")
        if data:
            logger.debug(f"📋 Dados: {data}")
            
    def log_response(self, response_data):
        logger.info(f"📤 RESPONSE enviado")
        logger.debug(f"📋 Dados de resposta: {response_data}")

monitor = ServerMonitor()

@app.list_tools()
async def list_tools() -> list[Tool]:
    """Lista ferramentas com logging detalhado"""
    monitor.log_request("LIST_TOOLS")
    logger.info("🔍 PROCESSANDO: Lista de ferramentas solicitada")
    
    tools = [
        Tool(
            name="say_hello",
            description="Saúda uma pessoa pelo nome",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "Nome da pessoa"}
                },
                "required": ["name"]
            }
        ),
        Tool(
            name="get_time",
            description="Retorna horário atual",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="debug_info",
            description="Informações de debug do servidor",
            inputSchema={"type": "object", "properties": {}}
        )
    ]
    
    logger.info(f"✅ RESPOSTA: {len(tools)} ferramentas retornadas")
    monitor.log_response(f"{len(tools)} tools")
    return tools

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Executa ferramenta com logging detalhado"""
    monitor.log_request("CALL_TOOL", {"name": name, "args": arguments})
    
    logger.info(f"🛠️ EXECUTANDO: {name}")
    logger.debug(f"📝 Argumentos recebidos: {arguments}")
    
    start_time = datetime.now()
    
    if name == "say_hello":
        logger.info("💬 Processando saudação...")
        result = f"🎉 Olá, {arguments.get('name', 'Anônimo')}! Servidor em {datetime.now().strftime('%H:%M:%S')}"
        
    elif name == "get_time":
        logger.info("⏰ Processando solicitação de horário...")
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        result = f"🕐 Horário atual: {current_time}"
        
    elif name == "debug_info":
        logger.info("🔍 Coletando informações de debug...")
        result = f"""🔧 Debug Info do Servidor:
📊 Conexões atendidas: {monitor.connection_count}
📨 Requests processados: {monitor.request_count}
⏰ Servidor ativo desde: {start_time.strftime('%H:%M:%S')}
🐍 Python PID: {sys.version}
📝 Tarefas em memória: {len(tasks)}"""
        
    else:
        logger.warning(f"❌ Ferramenta desconhecida: {name}")
        result = f"❌ Erro: Ferramenta '{name}' não encontrada"
    
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds() * 1000
    
    logger.info(f"✅ CONCLUÍDO: {name} em {duration:.2f}ms")
    logger.debug(f"📤 Resultado: {result}")
    
    monitor.log_response(result[:50] + "..." if len(result) > 50 else result)
    
    return [TextContent(type="text", text=result)]

async def main():
    """Servidor com monitoramento detalhado"""
    logger.info("=" * 80)
    logger.info("🚀 INICIANDO SERVIDOR MCP COM LOGS DETALHADOS")
    logger.info("=" * 80)
    logger.info("📁 Logs salvos em: mcp_server_detailed.log")
    logger.info("🔍 Level: DEBUG (máximo detalhamento)")
    logger.info("📡 Protocolo: JSON-RPC via stdio")
    logger.info("⏳ Aguardando conexões...")
    logger.info("-" * 80)
    
    try:
        from mcp.server.stdio import stdio_server
        
        async with stdio_server() as (read_stream, write_stream):
            monitor.log_connection()
            logger.info("✅ CLIENTE CONECTADO!")
            logger.info("📡 Streams configurados, iniciando comunicação...")
            
            await app.run(
                read_stream,
                write_stream,
                app.create_initialization_options()
            )
            
    except KeyboardInterrupt:
        logger.info("🛑 Servidor interrompido pelo usuário")
    except Exception as e:
        logger.error(f"❌ ERRO CRÍTICO: {e}")
    finally:
        logger.info("🔌 Servidor finalizado")
        logger.info("📊 Estatísticas finais:")
        logger.info(f"   Conexões: {monitor.connection_count}")
        logger.info(f"   Requests: {monitor.request_count}")

if __name__ == "__main__":
    asyncio.run(main()) 