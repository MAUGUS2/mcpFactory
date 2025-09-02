# 🚀 Guia Prático: Construindo um Servidor MCP

Este guia mostrará como construir um servidor MCP funcional passo a passo. Em vez de apresentar um bloco de código gigante, vamos construir nosso servidor de forma incremental, explicando cada conceito à medida que avançamos.

Nosso objetivo é criar um servidor com ferramentas para gerenciar uma lista de tarefas.

## ✅ Passo 1: Preparando o Ambiente

Antes de começar, garanta que você tenha o Python 3.11+ instalado. Em seguida, crie um ambiente virtual e instale as dependências necessárias:

```bash
# Instala a biblioteca principal do MCP e o Pydantic para validação de dados
pip install mcp pydantic
```

- **`mcp`**: A biblioteca que fornece as ferramentas para criar clientes e servidores MCP.
- **`pydantic`**: Usado internamente pelo `mcp` para validar os tipos de dados nas ferramentas, garantindo que as entradas e saídas estejam corretas.

## 🏗️ Passo 2: A Estrutura Mínima do Servidor

Vamos começar com o servidor mais simples possível. Crie o arquivo `src/servers/hello_world/server.py` com o seguinte conteúdo:

```python
# src/servers/hello_world/server.py
import asyncio
import logging
from mcp.server import Server as MCPServer

# 1. Configura um logger básico para vermos as mensagens do servidor
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 2. Cria uma instância do servidor, dando um nome a ele
server = MCPServer("task-manager-server")

# 3. Define a função principal que iniciará o servidor
async def main():
    logger.info("Iniciando o servidor...")
    # O servidor é executado dentro de um gerenciador de contexto
    async with server:
        await server.run()

# 4. Ponto de entrada padrão para executar o script Python
if __name__ == "__main__":
    asyncio.run(main())
```

**O que este código faz?**
- Ele cria uma instância de um `MCPServer`.
- A função `main` inicia o servidor e o mantém rodando para aceitar conexões.
- Se você executar este arquivo (`python src/servers/hello_world/server.py`), ele iniciará, mas ainda não fará nada útil, pois não tem ferramentas.

## 🛠️ Passo 3: Adicionando a Primeira Ferramenta

Uma "Tool" (ferramenta) é uma função que o servidor expõe para ser chamada por um cliente. Vamos adicionar uma ferramenta simples para testar.

Adicione o seguinte código ao seu `server.py`:

```python
# Adicione esta função logo após a linha `server = ...`

@server.tool()
async def say_hello(name: str) -> str:
    """
    Saúda uma pessoa pelo nome. A docstring é importante,
    pois ela será a descrição da ferramenta para o cliente.
    """
    logger.info(f"Executando say_hello para: {name}")
    return f"Olá, {name}! Bem-vindo ao servidor de tarefas."
```

**Analisando a ferramenta:**
- **`@server.tool()`**: Este é um decorador que registra a função `say_hello` como uma ferramenta MCP disponível no nosso servidor.
- **`name: str -> str`**: As anotações de tipo (type hints) são **essenciais**. O MCP as usa para criar um esquema de validação. Esta ferramenta espera um `name` do tipo `string` e retorna uma `string`.
- **Docstring**: A documentação da função se torna a descrição oficial da ferramenta, que os clientes (e LLMs) usarão para entender o que ela faz.

## 📈 Passo 4: Construindo o Gerenciador de Tarefas

Agora, vamos adicionar o núcleo da nossa funcionalidade. Usaremos uma simples lista em memória para armazenar as tarefas.

**1. Adicione o estado da lista de tarefas** no início do seu arquivo:

```python
# Adicione perto do topo, após a instância do servidor
# Em um projeto real, isso seria um banco de dados.
tasks = []
```

**2. Crie a ferramenta `add_task`** para adicionar novas tarefas:

```python
@server.tool()
async def add_task(description: str) -> str:
    """Adiciona uma nova tarefa à lista."""
    task_id = len(tasks) + 1
    task = {"id": task_id, "description": description, "done": False}
    tasks.append(task)
    logger.info(f"Tarefa adicionada: {task}")
    return f"✅ Tarefa #{task_id} ('{description}') foi adicionada."
```

**3. Crie a ferramenta `list_tasks`** para visualizar as tarefas:

```python
@server.tool()
async def list_tasks() -> str:
    """Lista todas as tarefas cadastradas."""
    if not tasks:
        return "Nenhuma tarefa na lista."

    result = "📝 Lista de Tarefas:\n"
    for task in tasks:
        status = "✅" if task["done"] else "⬜"
        result += f"{status} #{task['id']}: {task['description']}\n"
    return result
```

**4. Crie a ferramenta `complete_task`** para marcar uma tarefa como concluída:

```python
@server.tool()
async def complete_task(task_id: int) -> str:
    """Marca uma tarefa específica como concluída pelo seu ID."""
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            logger.info(f"Tarefa #{task_id} concluída.")
            return f"🎉 Tarefa #{task_id} marcada como concluída!"

    # Resposta caso a tarefa não seja encontrada
    return f"⚠️ Tarefa #{task_id} não encontrada."
```

## 🧪 Passo 5: Testando o Servidor

Com o servidor pronto, precisamos de um cliente para testá-lo. Crie um novo arquivo `test_client.py` na raiz do projeto.

```python
# test_client.py
import asyncio
from mcp.client import ClientSession
from mcp.client.stdio import stdio_client

async def main():
    server_command = {
        "command": "python",
        "args": ["src/servers/hello_world/server.py"]
    }

    # O stdio_client inicia o processo do servidor e conecta a ele
    async with stdio_client(server_command) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("🔌 Conexão com o servidor estabelecida!")

            # 1. Listar as ferramentas disponíveis
            tools = await session.list_tools()
            tool_names = [t.name for t in tools]
            print(f"\n🛠️ Ferramentas disponíveis: {tool_names}")

            # 2. Adicionar tarefas
            print("\n➕ Adicionando tarefas...")
            print(await session.call_tool("add_task", {"description": "Aprender MCP"}))
            print(await session.call_tool("add_task", {"description": "Testar o servidor"}))

            # 3. Listar as tarefas
            print("\n📋 Listando tarefas...")
            print(await session.call_tool("list_tasks", {}))

            # 4. Completar uma tarefa
            print("\n✅ Completando uma tarefa...")
            print(await session.call_tool("complete_task", {"task_id": 1}))

            # 5. Listar novamente para ver a mudança
            print("\n📋 Lista de tarefas atualizada:")
            print(await session.call_tool("list_tasks", {}))

if __name__ == "__main__":
    asyncio.run(main())
```

Agora, em seu terminal, execute o cliente:

```bash
python test_client.py
```

Você verá o cliente se conectar, chamar as ferramentas em sequência e imprimir os resultados, demonstrando que seu servidor está totalmente funcional.

## 🚀 Próximos Passos

Este guia cobriu o essencial para criar e testar um servidor MCP. A partir daqui, você pode explorar conceitos mais avançados:

- **Persistência de Dados:** Substitua a lista em memória por um banco de dados ou um arquivo JSON para que as tarefas não se percam quando o servidor reiniciar.
- **Tratamento de Erros:** Adicione blocos `try...except` em suas ferramentas para lidar com entradas inválidas ou outras falhas de forma mais robusta.
- **Recursos (`Resources`):** Além de ferramentas (ações), você pode expor "recursos", que são dados consultáveis (como um endpoint GET de uma API).
- **Integração com um Host:** Configure seu servidor para ser usado por uma aplicação de IA real, como o Claude Desktop.

---

💡 **Lembre-se**: A chave para um bom servidor MCP é criar ferramentas atômicas, bem documentadas e com tipos de dados claros. Isso torna a integração com clientes e LLMs muito mais fácil e confiável.