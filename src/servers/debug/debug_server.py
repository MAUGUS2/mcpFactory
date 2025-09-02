#!/usr/bin/env python3
"""
Servidor MCP com Debug Avançado
Monitora todas as mensagens JSON-RPC para entendimento profundo
"""

import json
import sys
import asyncio
from mcp.server import Server
from mcp.types import Tool, TextContent
from typing import Any

# Configurar logging detalhado
import logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('mcp_debug.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Wrapper para monitorar mensagens
class DebugWrapper:
    def __init__(self, stream, name):
        self.stream = stream
        self.name = name
    
    async def readline(self):
        line = await self.stream.readline()
        if line:
            try:
                # Tentar parsear como JSON
                data = json.loads(line.decode())
                logger.info(f"📥 {self.name} RECEIVED: {json.dumps(data, indent=2)}")
            except:
                logger.info(f"📥 {self.name} RAW: {line}")
        return line
    
    def write(self, data):
        if isinstance(data, (bytes, str)):
            try:
                # Se for JSON, logar formatado
                if isinstance(data, bytes):
                    text = data.decode()
                else:
                    text = data
                
                if text.strip():
                    json_data = json.loads(text)
                    logger.info(f"📤 {self.name} SENDING: {json.dumps(json_data, indent=2)}")
            except:
                logger.info(f"📤 {self.name} RAW: {data}")
        
        return self.stream.write(data)
    
    def __getattr__(self, name):
        return getattr(self.stream, name)

# Criar servidor com debug
app = Server("debug-server")

# Contador para estatísticas
stats = {
    "tools_called": 0,
    "messages_sent": 0,
    "messages_received": 0,
    "errors": 0
}

@app.list_tools()
async def list_tools() -> list[Tool]:
    """Lista ferramentas com debug"""
    logger.info("🔧 Listando ferramentas disponíveis")
    
    tools = [
        Tool(
            name="debug_info",
            description="Mostra informações de debug do servidor",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="slow_operation",
            description="Operação que demora 3 segundos (para testar timeout)",
            inputSchema={
                "type": "object",
                "properties": {
                    "message": {
                        "type": "string",
                        "description": "Mensagem para processar"
                    }
                },
                "required": ["message"]
            }
        ),
        Tool(
            name="error_test",
            description="Ferramenta que sempre falha (para testar error handling)",
            inputSchema={
                "type": "object",
                "properties": {
                    "error_type": {
                        "type": "string",
                        "description": "Tipo de erro",
                        "enum": ["value_error", "runtime_error", "custom_error"]
                    }
                },
                "required": ["error_type"]
            }
        ),
        Tool(
            name="memory_test",
            description="Testa persistência de dados no servidor",
            inputSchema={
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["set", "get", "clear"],
                        "description": "Ação na memória"
                    },
                    "key": {
                        "type": "string",
                        "description": "Chave para armazenar/recuperar"
                    },
                    "value": {
                        "type": "string",
                        "description": "Valor para armazenar (apenas para set)"
                    }
                },
                "required": ["action", "key"]
            }
        ),
        Tool(
            name="echo",
            description="Simplesmente ecoa a entrada (para testar serialização)",
            inputSchema={
                "type": "object",
                "properties": {
                    "data": {
                        "type": "object",
                        "description": "Dados para ecoar de volta"
                    }
                },
                "required": ["data"]
            }
        )
    ]
    
    logger.info(f"🔧 Retornando {len(tools)} ferramentas")
    return tools

# Memória persistente do servidor
server_memory = {}

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Executa ferramenta com debug detalhado"""
    stats["tools_called"] += 1
    
    logger.info(f"🚀 Executando ferramenta: {name}")
    logger.info(f"📊 Argumentos: {json.dumps(arguments, indent=2)}")
    
    try:
        if name == "debug_info":
            result = {
                "server_stats": stats.copy(),
                "memory_keys": list(server_memory.keys()),
                "server_info": {
                    "name": "debug-server",
                    "protocol": "MCP",
                    "transport": "stdio"
                }
            }
            return [TextContent(
                type="text", 
                text=f"🔍 Debug Info:\n{json.dumps(result, indent=2)}"
            )]
            
        elif name == "slow_operation":
            message = arguments.get("message", "")
            logger.info(f"⏰ Iniciando operação lenta com: {message}")
            
            # Simular operação demorada
            await asyncio.sleep(3)
            
            result = f"✅ Operação concluída após 3 segundos: {message.upper()}"
            logger.info(f"⏰ Operação lenta finalizada")
            
            return [TextContent(type="text", text=result)]
            
        elif name == "error_test":
            error_type = arguments.get("error_type", "value_error")
            stats["errors"] += 1
            
            logger.warning(f"💥 Gerando erro do tipo: {error_type}")
            
            if error_type == "value_error":
                raise ValueError("Este é um ValueError proposital para teste!")
            elif error_type == "runtime_error":
                raise RuntimeError("Este é um RuntimeError proposital para teste!")
            else:
                raise Exception("Este é um erro customizado para teste!")
                
        elif name == "memory_test":
            action = arguments["action"]
            key = arguments["key"]
            
            if action == "set":
                value = arguments.get("value", "")
                server_memory[key] = value
                result = f"💾 Armazenado: {key} = {value}"
                
            elif action == "get":
                value = server_memory.get(key, "CHAVE_NAO_ENCONTRADA")
                result = f"📖 Recuperado: {key} = {value}"
                
            elif action == "clear":
                if key in server_memory:
                    del server_memory[key]
                    result = f"🗑️ Removido: {key}"
                else:
                    result = f"❌ Chave não encontrada: {key}"
                    
            logger.info(f"💾 Operação de memória: {action} -> {result}")
            return [TextContent(type="text", text=result)]
            
        elif name == "echo":
            data = arguments.get("data", {})
            result = f"🔄 Echo: {json.dumps(data, indent=2)}"
            
            return [TextContent(type="text", text=result)]
            
        else:
            raise ValueError(f"Ferramenta desconhecida: {name}")
            
    except Exception as e:
        stats["errors"] += 1
        logger.error(f"💥 Erro executando {name}: {e}")
        raise

async def main():
    """Função principal com debug wrapper"""
    logger.info("🚀 Iniciando servidor MCP com debug avançado")
    logger.info("📝 Logs sendo salvos em: mcp_debug.log")
    
    # Importar transporte stdio
    from mcp.server.stdio import stdio_server
    
    # Executar servidor com debug wrapper
    async with stdio_server() as (read_stream, write_stream):
        # Envolver streams com debug
        debug_read = DebugWrapper(read_stream, "READ")
        debug_write = DebugWrapper(write_stream, "WRITE")
        
        logger.info("📡 Servidor pronto para conexões")
        
        await app.run(
            debug_read,
            debug_write,
            app.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main()) 