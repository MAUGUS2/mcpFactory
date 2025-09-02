# 📚 FastMCP Advanced Concepts

After mastering tool creation and the debugging workflow, you can enhance your server with FastMCP's advanced concepts. This guide covers resources, prompts, and the implementation of the modern StreamableHTTP transport.

## Exposing Data with `Resources`

While `Tools` are actions (verbs), `Resources` are data (nouns). They allow a client to query the state or configuration of your server in a standardized way.

### How to Use

Use the `@server.resource` decorator on a function that returns data. FastMCP will handle serializing the return object (like a Pydantic model or a dictionary) into JSON.

```python
from fastmcp import McpServer
from pydantic import BaseModel

server = McpServer()

# 1. Define a data model (optional, but recommended)
class ServerStats(BaseModel):
    version: str
    tools_loaded: int
    uptime_seconds: float

# 2. Create a function that returns this model
stats_data = ServerStats(version="1.0.0", tools_loaded=5, uptime_seconds=3600.0)

# 3. Expose the function as a Resource
@server.resource
async def server_statistics() -> ServerStats:
    """Returns runtime statistics for the server."""
    # In a real case, you would calculate this data dynamically
    return stats_data
```

A client can now query `server_statistics` to get a structured JSON object with the server's stats.

## Guiding the AI with `Prompts`

`Prompts` are text templates that you can provide to guide an LLM's behavior when interacting with your server. They serve as an "instruction manual" for the AI.

### How to Use

Use the `@server.prompt` decorator. The function should return a string, which will be the content of the prompt.

```python
@server.prompt
async def task_manager_persona() -> str:
    """Defines the persona and instructions for a task-managing LLM."""
    return (
        "You are a task management assistant. Your sole function is to "
        "help the user organize their tasks using the available tools. "
        "Be concise and direct. Use the `add_task`, `list_tasks`, and "
        "`complete_task` tools to fulfill user requests."
    )
```

An AI client can load this prompt to set up the LLM's system prompt before starting a conversation.

## The Future of Transport: `StreamableHTTP`

As seen in the architecture guide, `StreamableHTTP` is the evolution of the HTTP transport, combining simplicity and power. FastMCP supports this mode.

### Implementing with FastMCP

The main change when using StreamableHTTP is that all communication happens on a **single endpoint**. FastMCP simplifies this with the `server.handle_streamable_http()` method.

Here is an example of how a server would be structured to use this transport:

```python
# streamable_server.py
import asyncio
from fastmcp import McpServer
from fastapi import FastAPI, Request, Response

# Use FastAPI as the ASGI web server
app = FastAPI()
server = McpServer(name="streamable-server")

@server.tool
async def my_tool(param: str) -> str:
    return f"The parameter was: {param}"

# 1. Create a single endpoint that captures all MCP requests
@app.post("/mcp/")
async def mcp_endpoint(request: Request) -> Response:
    # 2. Pass the request to the FastMCP handler
    return await server.handle_streamable_http(request)

# 3. The entry point now starts the FastAPI server
if __name__ == "__main__":
    import uvicorn
    # Use uvicorn to run the FastAPI application
    uvicorn.run(app, host="0.0.0.0", port=8080)
```

**Analyzing the changes:**
1.  **Web Framework:** You use an ASGI framework like [FastAPI](https://fastapi.tiangolo.com/) to manage web requests.
2.  **Single Endpoint:** Instead of FastMCP running its own server, you define a single route (`/mcp/`) that delegates all the work to `server.handle_streamable_http()`.
3.  **ASGI Runner:** The server is started with an industry-standard runner like `uvicorn`.

This approach offers maximum flexibility and compatibility with modern web infrastructure, making it the recommended path for production applications.

---

💡 **Conclusion**: With `Resources`, `Prompts`, and support for `StreamableHTTP`, FastMCP provides all the necessary tools to build robust, scalable, and future-proof MCP servers.
