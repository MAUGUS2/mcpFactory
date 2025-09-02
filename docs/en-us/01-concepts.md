# 📚 Basic MCP Concepts

## 🎯 What is the Model Context Protocol?

The **Model Context Protocol (MCP)** is an open standard developed by Anthropic that solves a fundamental problem: how to connect AI models with the outside world in a standardized and secure way.

### 📊 The Problem MCP Solves

Before MCP, integrating an LLM with external tools was complex and proprietary. Each connection required a custom adapter, resulting in a fragmented ecosystem.

MCP introduces a universal abstraction layer, simplifying communication.

```
LLM → MCP Client → Universal Protocol → MCP Server (Tool A)
                                     → MCP Server (Tool B)
                                     → MCP Server (Tool C)
```

## 🔧 Key Components

The four pillars of MCP form a robust and decoupled architecture.

```mermaid
%%{
  init: {
    'theme': 'base',
    'themeVariables': {
      'background': '#282a36',
      'primaryColor': '#44475a',
      'primaryTextColor': '#f8f8f2',
      'lineColor': '#ffb86c',
      'nodeBorder': '#ffb86c',
      'textColor': '#f8f8f2'
    }
  }
}%%
graph TD
    subgraph "User Environment"
        A["AI Application / Host"]
    end

    subgraph "MCP Protocol"
        B["MCP Client"]
        C["MCP Server"]
    end

    subgraph "External World"
        D["File System"]
        E["APIs (GitHub, etc)"]
        F["Database"]
    end

    A -- Manages --> B
    B -- JSON-RPC Communication --> C
    C -- Accesses --> D
    C -- Accesses --> E
    C -- Accesses --> F
```

- **Host (AI Application):** The application that uses the LLM (e.g., Claude, Cursor). It manages clients and security.
- **Client (MCP Client):** The component that implements the protocol to communicate with a server.
- **Server (MCP Server):** Exposes tools and data from a specific source (files, APIs, etc.).
- **Protocol:** The JSON-RPC-based specification that standardizes messages.

## 🌟 Advantages of MCP

MCP offers clear benefits for both tool developers and end-users.

| For Developers 👨‍💻 | For Users 👤 |
| :--- | :--- |
| ✅ **Single Integration** | ✅ **Relevant and Updated Context** |
| ✅ **Dynamic Tool Discovery** | ✅ **Security and Granular Control** |
| ✅ **Structured Data Validation** | ✅ **Flexibility to Add Tools** |

## 🔐 Security in MCP

Security is a fundamental pillar, implemented through multiple layers:

- 🔑 **OAuth 2.1 Authentication:** Ensures that only authorized clients can access protected resources.
- 👤 **User Isolation:** Each user operates in an isolated session, preventing data leakage.
- 🛡️ **Permission Control:** Servers can define and validate permissions for each action or resource.
- 📜 **Auditing:** All operations can be logged, creating a clear trail of activities.

## 🚀 Practical Example

Here’s how a tool for reading files is exposed through an MCP server:

```python
# MCP server exposing a file-reading tool
@server.tool()
async def read_file(path: str) -> str:
    """Securely reads the content of a file."""
    # The server always validates if the path is allowed
    if not is_safe_path(path):
        raise PermissionError(f"Access to path '{path}' denied.")
    
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()
```

The AI can then use this tool naturally and securely:
- **User:** "What are the contents of the `config.json` file?"
- **AI:** *(Uses the `read_file` tool)* "The file contains the following settings..."

## 🎓 Next Steps

Now that you understand the basic concepts, let's dive deeper:

- **[Detailed Architecture](./02-architecture.md):** How the components communicate in detail.
- **[Practical Guide](./03-guide.md):** Build your first functional MCP server.

---

💡 **Tip**: Think of MCP as a "universal API" for AI. It standardizes how models access the outside world, making integrations simpler, more secure, and scalable.
