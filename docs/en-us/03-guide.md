# 🚀 Practical Guide: Building an MCP Server

This guide will show you how to build a functional MCP server step by step. Instead of presenting a giant block of code, we will build our server incrementally, explaining each concept as we go.

Our goal is to create a server with tools to manage a to-do list.

## ✅ Step 1: Preparing the Environment

Before starting, ensure you have Python 3.11+ installed. Then, create a virtual environment and install the necessary dependencies:

```bash
# Installs the main MCP library and Pydantic for data validation
pip install mcp pydantic
```

- **`mcp`**: The library that provides the tools to create MCP clients and servers.
- **`pydantic`**: Used internally by `mcp` to validate data types in tools, ensuring that inputs and outputs are correct.

## 🏗️ Step 2: The Minimal Server Structure

Let's start with the simplest possible server. Create the file `src/servers/hello_world/server.py` with the following content:

```python
# src/servers/hello_world/server.py
import asyncio
import logging
from mcp.server import Server as MCPServer

# 1. Configure a basic logger to see server messages
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 2. Create a server instance, giving it a name
server = MCPServer("task-manager-server")

# 3. Define the main function that will start the server
async def main():
    logger.info("Starting the server...")
    # The server is run within a context manager
    async with server:
        await server.run()

# 4. Standard entry point to run the Python script
if __name__ == "__main__":
    asyncio.run(main())
```

**What this code does:**
- It creates an instance of an `MCPServer`.
- The `main` function starts the server and keeps it running to accept connections.
- If you run this file (`python src/servers/hello_world/server.py`), it will start, but it won't do anything useful yet, as it has no tools.

## 🛠️ Step 3: Adding the First Tool

A "Tool" is a function that the server exposes to be called by a client. Let's add a simple tool for testing.

Add the following code to your `server.py`:

```python
# Add this function right after the `server = ...` line

@server.tool()
async def say_hello(name: str) -> str:
    """
    Greets a person by name. The docstring is important,
    as it will be the tool's description for the client.
    """
    logger.info(f"Executing say_hello for: {name}")
    return f"Hello, {name}! Welcome to the to-do server."
```

**Analyzing the tool:**
- **`@server.tool()`**: This is a decorator that registers the `say_hello` function as an available MCP tool on our server.
- **`name: str -> str`**: Type hints are **essential**. MCP uses them to create a validation schema. This tool expects a `name` of type `string` and returns a `string`.
- **Docstring**: The function's documentation becomes the official description of the tool, which clients (and LLMs) will use to understand what it does.

## 📈 Step 4: Building the Task Manager

Now, let's add our core functionality. We will use a simple in-memory list to store the tasks.

**1. Add the task list state** at the beginning of your file:

```python
# Add near the top, after the server instance
# In a real project, this would be a database.
tasks = []
```

**2. Create the `add_task` tool** to add new tasks:

```python
@server.tool()
async def add_task(description: str) -> str:
    """Adds a new task to the list."""
    task_id = len(tasks) + 1
    task = {"id": task_id, "description": description, "done": False}
    tasks.append(task)
    logger.info(f"Task added: {task}")
    return f"✅ Task #{task_id} ('{description}') was added."
```

**3. Create the `list_tasks` tool** to view the tasks:

```python
@server.tool()
async def list_tasks() -> str:
    """Lists all registered tasks."""
    if not tasks:
        return "No tasks on the list."

    result = "📝 To-Do List:\n"
    for task in tasks:
        status = "✅" if task["done"] else "⬜"
        result += f"{status} #{task['id']}: {task['description']}\n"
    return result
```

**4. Create the `complete_task` tool** to mark a task as done:

```python
@server.tool()
async def complete_task(task_id: int) -> str:
    """Marks a specific task as complete by its ID."""
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            logger.info(f"Task #{task_id} completed.")
            return f"🎉 Task #{task_id} marked as complete!"

    # Response if the task is not found
    return f"⚠️ Task #{task_id} not found."
```

## 🧪 Step 5: Testing the Server

With the server ready, we need a client to test it. Create a new file `test_client.py` in the project root.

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

    # The stdio_client starts the server process and connects to it
    async with stdio_client(server_command) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("🔌 Connection with the server established!")

            # 1. List available tools
            tools = await session.list_tools()
            tool_names = [t.name for t in tools]
            print(f"\n🛠️ Available tools: {tool_names}")

            # 2. Add tasks
            print("\n➕ Adding tasks...")
            print(await session.call_tool("add_task", {"description": "Learn MCP"}))
            print(await session.call_tool("add_task", {"description": "Test the server"}))

            # 3. List the tasks
            print("\n📋 Listing tasks...")
            print(await session.call_tool("list_tasks", {}))

            # 4. Complete a task
            print("\n✅ Completing a task...")
            print(await session.call_tool("complete_task", {"task_id": 1}))

            # 5. List again to see the change
            print("\n📋 Updated task list:")
            print(await session.call_tool("list_tasks", {}))

if __name__ == "__main__":
    asyncio.run(main())
```

Now, in your terminal, run the client:

```bash
python test_client.py
```

You will see the client connect, call the tools in sequence, and print the results, demonstrating that your server is fully functional.

## 🚀 Next Steps

This guide covered the essentials for creating and testing an MCP server. From here, you can explore more advanced concepts:

- **Data Persistence:** Replace the in-memory list with a database or a JSON file so that tasks are not lost when the server restarts.
- **Error Handling:** Add `try...except` blocks in your tools to handle invalid inputs or other failures more robustly.
- **Resources:** In addition to tools (actions), you can expose "resources," which are queryable data (like a GET endpoint of an API).
- **Host Integration:** Configure your server to be used by a real AI application, like Claude Desktop.

---

💡 **Remember**: The key to a good MCP server is to create atomic, well-documented tools with clear data types. This makes integration with clients and LLMs much easier and more reliable.
