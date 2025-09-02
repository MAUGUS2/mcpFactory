# 🛠️ FastMCP Development Tools

FastMCP comes with two powerful command-line tools that dramatically speed up the development and debugging cycle. Understanding the difference between them is key to an efficient workflow.

The two tools are:
- `fastmcp dev`: For **interactive** development and testing with a web interface.
- `fastmcp inspect`: For **static analysis** and validation of your server.

## Interactive Testing with `fastmcp dev`

This is your main companion during development. The `dev` mode starts your server and provides a full-featured web interface to test it.

### How to Use

To start development mode, run:

```bash
# The 'dev' command expects the path to your server file
uv run fastmcp dev your_server.py
```

### What It Does

1.  **Starts the Server:** Runs your server code in a managed process.
2.  **Web Interface:** Starts a local web server (usually on port 8000) and opens it in your browser.
3.  **Hot-Reloading:** Monitors your code files. Whenever you save a change, the server is automatically restarted with the new code.

### The Visual Interface

The `dev` mode web interface allows you to:

- **View Tools:** Lists all the `Tools`, `Resources`, and `Prompts` that your server exposes.
- **Execute Tools:** For each tool, it generates a form where you can enter the arguments.
- **See Results:** When you run a tool, the raw JSON response from the server is displayed, allowing you to verify that the result is correct.

> **When to use `dev`?**
> Use it 99% of the time during active development. It's the fastest way to visually test every change you make to the code.

## Static Analysis with `fastmcp inspect`

The `inspect` mode is different: it doesn't run your server interactively. Instead, it performs a static analysis of your code to validate the MCP implementation.

### How to Use

```bash
# The 'inspect' command also expects the path to the file
uv run fastmcp inspect your_server.py
```

### What It Does

1.  **Doesn't Run the Server:** It imports your code but doesn't run it to accept connections.
2.  **Analyzes the Server Instance:** It finds your `McpServer` instance and inspects all registered tools, resources, and prompts.
3.  **Generates a Report:** It creates a `server-info.json` file in your directory. This file contains a detailed representation of everything your server exposes, including tool names, descriptions (from docstrings), and input/output schemas (from type hints).

### The `server-info.json` Report

This file is extremely useful for:

- **Schema Debugging:** Verifying that data types and default values have been inferred correctly.
- **Continuous Integration (CI/CD):** You can use a script to run `inspect` in a CI environment to ensure that code changes haven't broken the server definition.
- **Automatic Documentation:** The JSON can be used to generate API documentation automatically.

> **When to use `inspect`?**
> Use it when you want a "snapshot" of your server's capabilities. It's ideal for automated validation, pre-commit hooks, and for understanding how FastMCP is interpreting your code.

## Summary: `dev` vs. `inspect`

| Feature | `fastmcp dev` | `fastmcp inspect` |
| :--- | :--- | :--- |
| **Purpose** | Interactive Testing | Static Analysis |
| **Output** | Web Interface | `server-info.json` File |
| **Runs Server?** | ✅ Yes | ❌ No |
| **Main Use Case** | Active Development | Validation & CI/CD |

---

💡 **Next Step**: Now that you know how to develop and debug, let's explore more advanced topics. Head over to the **[Advanced Concepts](./04-advanced-concepts.md)** guide.
