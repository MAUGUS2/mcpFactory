import asyncio
import logging
from fastmcp import Client

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def main():
    logger.info("🎯 Iniciando Cliente FastMCP para o Hello World Server")
    logger.info("📡 Conectando ao servidor via HTTP: http://127.0.0.1:8080/mcp/")
    logger.info("❗️ Lembre-se de iniciar o servidor primeiro!")
    logger.info("—" * 80)

    client = Client("http://127.0.0.1:8080/mcp/")

    try:
        async with client:
            logger.info("✅ Conexão com o servidor estabelecida com sucesso!")

            logger.info("—" * 50)
            logger.info("📋 LISTANDO FERRAMENTAS DISPONÍVEIS")
            logger.info("—" * 50)

            tools = await client.list_tools()
            logger.info(f"🛠️  Encontradas {len(tools)} ferramentas:")
            for i, tool in enumerate(tools, 1):
                logger.info(f"   {i}. {tool.name} - {tool.description}")

            logger.info("—" * 50)
            logger.info("🧪 TESTANDO FERRAMENTAS")
            logger.info("—" * 50)

            logger.info("🗣️  Testando ferramenta: say_hello")
            result = await client.say_hello(name="Cliente FastMCP")
            logger.info(f"   ✅ Resultado: {result}")

            logger.info("🧮 Testando ferramenta: calculate")
            result = await client.calculate(operation="multiply", a=9, b=8)
            logger.info(f"   ✅ Resultado: {result}")

            logger.info("➕ Testando sistema de tarefas")

            await client.add_task(description="Aprender FastMCP")
            await client.add_task(description="Criar um projeto incrível")
            logger.info("   ✅ Tarefas adicionadas.")

            tasks_list = await client.list_tasks()
            logger.info(f"📜 Lista de tarefas inicial:\n{tasks_list}")

            completion_result = await client.complete_task(task_id=1)
            logger.info(f"   ✅ Resultado da conclusão: {completion_result}")

            final_tasks_list = await client.list_tasks()
            logger.info(f"📜 Lista de tarefas final:\n{final_tasks_list}")

            logger.info("❌ Testando erro: chamada de ferramenta inexistente")
            try:
                await client.call_tool("ferramenta_que_nao_existe")
            except Exception as e:
                logger.info(f"   ✅ Erro capturado como esperado: {e}")

    except Exception as e:
        logger.error(f"❌ Falha ao conectar ou comunicar com o servidor: {e}")
        logger.error("💡 Verifique se o servidor está em execução:")
        logger.error("   uv run python src/servers/hello_world/fastmcp/helloWorld_server_fastmcp_http.py")

    logger.info("—" * 80)
    logger.info("🎉 Teste do cliente FastMCP concluído!")


if __name__ == "__main__":
    asyncio.run(main())