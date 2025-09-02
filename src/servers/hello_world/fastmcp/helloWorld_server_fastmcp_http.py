import logging
from fastmcp import FastMCP, Context
from typing import List, Literal

# ═══════════════════════════════════════════════════════════════════════════════
#                              CONFIGURAÇÃO DE LOGS
# ═══════════════════════════════════════════════════════════════════════════════

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ═══════════════════════════════════════════════════════════════════════════════
#                           INICIALIZAÇÃO DO SERVIDOR
# ═══════════════════════════════════════════════════════════════════════════════

# FastMCP simplifies server creation to a single line
mcp = FastMCP(
    "FastMCP Hello World Server"
)

# The task list now becomes a simple global variable, naturally persistent
tasks = []
task_id_counter = 1

# ═══════════════════════════════════════════════════════════════════════════════
#                             DEFINIÇÃO DAS TOOLS
#                   (Each tool is a simple decorated function)
# ═══════════════════════════════════════════════════════════════════════════════

# ─────────────────────────────────────────────────────────────────────────
# 🗣️  TOOL 1: SAUDAÇÃO
# ─────────────────────────────────────────────────────────────────────────
@mcp.tool
async def say_hello(name: str, ctx: Context = None) -> str:
    """
    Saúda uma pessoa pelo nome de forma amigável.

    Args:
        name: Nome da pessoa para saudar.
        ctx: The context object for logging.
    """
    logger.info(f"🗣️  Executing say_hello for '{name}'")
    await ctx.info(f"💬 Generating greeting for {name}...")
    result = f"Olá, {name}! Bem-vindo ao mundo do FastMCP! 👋"
    await ctx.info(f"✅ Greeting generated: '{result}'")
    return result

# ─────────────────────────────────────────────────────────────────────────
# 🧮  TOOL 2: CALCULADORA
# ─────────────────────────────────────────────────────────────────────────
@mcp.tool
async def calculate(
    operation: Literal["add", "subtract", "multiply", "divide"],
    a: float,
    b: float,
    ctx: Context = None
) -> str:
    """
    Realiza operações matemáticas básicas (soma, subtração, multiplicação, divisão).

    Args:
        operation: Tipo de operação matemática.
        a: Primeiro número da operação.
        b: Segundo número da operação.
        ctx: The context object for logging.
    """
    logger.info(f"🧮 Executing calculate: {a} {operation} {b}")
    await ctx.info(f"Calculating {a} {operation} {b}...")

    if operation == "add":
        calc_result = a + b
    elif operation == "subtract":
        calc_result = a - b
    elif operation == "multiply":
        calc_result = a * b
    elif operation == "divide":
        if b == 0:
            await ctx.error("Division by zero attempted.")
            return "❌ Erro: Divisão por zero não é permitida."
        calc_result = a / b

    result = f"🧮 Resultado de {a} {operation} {b} = {calc_result}"
    await ctx.info(f"✅ Calculation complete: {result}")
    return result

# ─────────────────────────────────────────────────────────────────────────
# ➕  TOOL 3: ADICIONAR TAREFA
# ─────────────────────────────────────────────────────────────────────────
@mcp.tool
async def add_task(description: str, ctx: Context = None) -> str:
    """
    Adiciona uma nova tarefa à lista de tarefas.

    Args:
        description: Descrição detalhada da tarefa.
        ctx: The context object for logging.
    """
    global task_id_counter
    logger.info(f"➕ Executing add_task: '{description}'")
    await ctx.info(f"Adding new task: '{description}'")

    task = {
        "id": task_id_counter,
        "description": description,
        "done": False
    }
    tasks.append(task)
    task_id_counter += 1

    result = f"✅ Tarefa #{task['id']} adicionada com sucesso: '{description}'"
    await ctx.info(f"✅ Task added: #{task['id']}")
    return result

# ─────────────────────────────────────────────────────────────────────────
# 📜  TOOL 4: LISTAR TAREFAS
# ─────────────────────────────────────────────────────────────────────────
@mcp.tool
async def list_tasks(ctx: Context = None) -> str:
    """
    Lista todas as tarefas cadastradas com seus status.

    Args:
        ctx: The context object for logging.
    """
    logger.info("📜 Executing list_tasks")
    await ctx.info("Fetching all tasks...")

    if not tasks:
        await ctx.info("No tasks found.")
        return "📭 Nenhuma tarefa cadastrada ainda."

    result_lines = ["📝 Lista de Tarefas:"]
    for task in tasks:
        status = "✅" if task["done"] else "⬜"
        result_lines.append(f"{status} #{task['id']}: {task['description']}")

    result = "\n".join(result_lines)
    await ctx.info(f"✅ Found {len(tasks)} tasks.")
    return result

# ─────────────────────────────────────────────────────────────────────────
# ✅  TOOL 5: COMPLETAR TAREFA
# ─────────────────────────────────────────────────────────────────────────
@mcp.tool
async def complete_task(task_id: int, ctx: Context = None) -> str:
    """
    Marca uma tarefa específica como concluída.

    Args:
        task_id: ID numérico da tarefa a ser marcada como concluída.
        ctx: The context object for logging.
    """
    logger.info(f"✅ Executing complete_task for task_id: {task_id}")
    await ctx.info(f"Attempting to complete task #{task_id}...")

    task_found = False
    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                await ctx.warning(f"Task #{task_id} was already completed.")
                return f"⚠️ Tarefa #{task_id} já estava marcada como concluída."
            task["done"] = True
            result = f"🎉 Tarefa #{task_id} marcada como concluída!"
            await ctx.info(f"✅ Task #{task_id} marked as done.")
            task_found = True
            break

    if not task_found:
        await ctx.error(f"Task #{task_id} not found.")
        result = f"❌ Tarefa #{task_id} não foi encontrada."

    return result


# ═══════════════════════════════════════════════════════════════════════════════
#                               FUNÇÃO PRINCIPAL
#                        (Inicialização e execução do servidor)
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    """
    🚀 PONTO DE ENTRADA DO SERVIDOR FASTMCP
    
    Com FastMCP, a execução do servidor é uma única linha.
    Ele automaticamente gerencia o servidor HTTP, portas, e o protocolo JSON-RPC.
    """
    logger.info("🚀 Iniciando servidor Hello World com FastMCP...")
    logger.info("🔌 Usando transporte HTTP na porta 8080")
    logger.info("⏳ Para testar, execute o cliente: helloWorld_client_fastmcp_http.py")
    logger.info("🛑 Para parar: Ctrl+C")
    logger.info("─" * 80)

    # This single command starts the HTTP server and makes the tools available
    mcp.run(transport="http", port=8080)
