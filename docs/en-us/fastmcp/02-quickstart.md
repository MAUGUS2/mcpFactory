# ⚡ FastMCP Quickstart

This practical guide will show you how to install FastMCP and create a functional server in minutes. The goal is to get from zero to a testable server as quickly as possible.

## 1. Installation

First, add `fastmcp` to your Python environment using `uv`:

```bash
# The `uv pip install` command adds the dependency to your virtual environment
uv pip install fastmcp
```

This will install the framework and all its dependencies, including Pydantic for data validation.

## 2. Creating the Minimal Server

FastMCP shines in its simplicity. Create a file, for example, `my_server.py`, with the following code:

```python
# my_server.py
import asyncio
from fastmcp import McpServer

# 1. Create a server instance
# The name is optional but recommended for identification.
server = McpServer(name="my-first-server")

# 2. Define a tool with the @server.tool decorator
@server.tool
async def greeting(name: str) -> str:
    """Returns a personalized greeting.
    The docstring is used as the tool's description.
    """
    return f"Hello, {name}! Welcome to FastMCP."

# 3. Entry point to run the server
async def main():
    await server.run_async()

if __name__ == "__main__":
    # By default, the server runs using the STDIO transport
    asyncio.run(main())
```

**Analyzing the code:**
- **`from fastmcp import McpServer`**: We import the main class from the framework.
- **`server = McpServer(...)`**: We create our server instance.
- **`@server.tool`**: This simple decorator is all that's needed to expose the `greeting` function as an MCP tool. FastMCP uses the type hints (`name: str`, `-> str`) and the docstring to automatically generate the tool's schema and description.
- **`server.run_async()`**: Starts the server and keeps it waiting for connections.

## 3. Testing the Server

With the server coded, the easiest and most interactive way to test it is by using FastMCP's development mode, which provides a visual web interface.

Open your terminal and run the following command:

```bash
# Use 'uv run' to execute the 'fastmcp' command from the installed package
uv run fastmcp dev my_server.py
```

This command will do two things:
1.  Start your `my_server.py` in development mode, with hot-reloading.
2.  Provide a link to a development web interface that it will open in your browser.

In this interface, you will be able to see your `greeting` tool, fill in the `name` argument in a form, and see the server's response in real-time.

## 🎉 Congratulations!

You have just created and tested a functional MCP server using FastMCP. You didn't have to write any JSON parsing code, manage processes, or build a testing interface—the framework handled everything.

---

💡 **Next Step**: Now that you've had a visual experience, let's understand the two main development tools FastMCP offers. Head over to the **[Development Tools Guide](./03-development-tools.md)**.
