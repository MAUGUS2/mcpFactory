# 🏗️ MCP Architecture Guide

This guide details the architecture of the Model Context Protocol (MCP), explaining its components and how they interact. The structure follows a logical order, from the most general concept to the most specific details, to build a solid understanding of the protocol.

## 🏛️ The Client-Server Model

At its core, MCP operates on a decoupled client-server model. The goal is to standardize how an AI application (the **Host**) consumes external tools and data (the **Servers**).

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
    subgraph Host [AI Application]
        A[Claude / Cursor]
    end

    subgraph Protocol
        B(MCP Client)
        C(MCP Server)
    end

    subgraph Tools
        D[File System]
        E[External APIs]
        F[Databases]
    end

    A -- Manages --> B
    B -- Standardized Communication --> C
    C -- Exposes --> D
    C -- Exposes --> E
    C -- Exposes --> F
```

- **Host:** The application the end-user interacts with (e.g., an AI-powered code editor, a desktop assistant).
- **MCP Client:** A component within the Host that speaks the MCP "language".
- **MCP Server:** An independent process that exposes a set of tools over a specific data source (e.g., a server to interact with Git, another to access a database).

## 🚦 The Language: JSON-RPC Messages

The "language" all components speak is **JSON-RPC 2.0**. It's a lightweight protocol that defines the structure of the exchanged messages. There are three types of messages:

- **➡️ Request:** A question or command sent from the Client to the Server. It always expects a response and has an `id` for tracking.
  - *Example: "What tools do you have?" (`tools/list`)*

- **⬅️ Response:** The answer to a Request, sent by the Server. It contains the same `id` as the original question and a `result` (success) or `error` (failure) field.
  - *Example: "Here is the list of tools."*

- **💨 Notification:** An informational message that does not require a response. It's like a warning or a status update. It has no `id`.
  - *Example: "The progress of your long-running task is 50%." (`$/progress`)*

## 🚛 The Transport: How Messages Travel

The MCP protocol is transport-agnostic, but the community has consolidated three main approaches, each with a clear purpose, representing a natural evolution from development to production.

| Aspect | 🔌 STDIO | 🌐 HTTP/SSE | 🚀 StreamableHTTP |
| :--- | :--- | :--- | :--- |
| **Ideal Use** | Local Development | Web Production (Current) | **Web Production (Future)** |
| **Communication** | Streams (`stdin`/`stdout`) | Multiple Endpoints + SSE | **Single Endpoint** |
| **Streaming** | Bidirectional | Unidirectional (SSE) | **Bidirectional** |
| **Complexity** | Low | Medium | Low (in code) |
| **Infrastructure** | None | Requires SSE support | **Compatible with everything** |

### 1. **STDIO (Standard I/O)**
- **How it works:** The Client starts the Server process and communicates directly through the standard input and output channels.
- **Pros:** Simple, fast for prototyping, no need for network ports.
- **Cons:** Limited to a single client, difficult to manage and scale.

### 2. **HTTP/SSE (Server-Sent Events)**
- **How it works:** The Server operates as a standard web server, with multiple endpoints (e.g., `/mcp/tools/list`, `/mcp/tools/call`). For notifications, the client maintains an open connection to a streaming endpoint (SSE).
- **Pros:** Allows multiple clients, familiar to web developers.
- **Cons:** Streaming is only from server to client. Can be complex to manage in infrastructures with load balancers and proxies.

### 3. **StreamableHTTP (The Future)**
- **How it works:** The evolution of the HTTP model. All communication happens on a **single endpoint** (e.g., `POST /mcp/`). The connection can be "upgraded" to a bidirectional stream when needed, allowing both the client and server to send messages at any time.
- **Pros:** **The best of both worlds.** The simplicity of a single endpoint, the power of bidirectional streaming, and full compatibility with modern web infrastructures (load balancers, API gateways, etc.), making it ideal for large-scale production.

## 🔄 The Dialogue: Connection Lifecycle

Regardless of the transport, a typical MCP conversation follows three steps:

1.  **`initialize` (The Handshake):** The Client introduces itself, and both exchange their capabilities.
2.  **`tools/list` (The Menu):** The Client asks what tools are available.
3.  **`tools/call` (The Order):** The Client chooses and executes a tool with the necessary arguments.

## 🧰 The Vocabulary: Tools, Resources, and Prompts

A server's "menu" can offer different types of capabilities:

- **`Tools` 🔨:** Actions the server can perform (functions, like `read_file`).
- **`Resources` 📄:** Data the server can provide (objects, like the current configuration).
- **`Prompts` 💬:** Text templates that can be reused by the client.

## 🛡️ Security: Protecting the Communication

Security is a pillar of MCP, implemented in layers:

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
    subgraph "Security Layers"
        direction LR
        A(Encryption<br>HTTPS/TLS) --> B(Authentication<br>OAuth 2.1)
        B --> C(Authorization<br>Permission Validation)
        C --> D(Isolation<br>User Sessions)
    end
```

1.  **Encryption:** Protects data in transit.
2.  **Authentication:** Validates who the client is.
3.  **Authorization:** Verifies what the client is allowed to do.
4.  **Isolation:** Ensures that one client cannot see or affect another's data.

## 📊 Summary: Complete Data Flow

This final diagram brings all the concepts together, showing a complete interaction from the user's query to the AI's final response.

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
sequenceDiagram
    participant User as 👤 User
    participant AI_App as 🤖 AI App
    participant MCP_Client as 🔌 MCP Client
    participant MCP_Server as 📡 MCP Server
    participant Resource as 📂 Resource

    User->>AI_App: "Read the config.json file"
    AI_App->>MCP_Client: Identifies need to read file
    MCP_Client->>MCP_Server: Request: tools/call("read_file", {path: "config.json"})
    MCP_Server->>MCP_Server: Validates access permissions
    MCP_Server->>Resource: Accesses the file on disk
    Resource-->>MCP_Server: Returns file content
    MCP_Server-->>MCP_Client: Successful response (result)
    MCP_Client-->>AI_App: Delivers the file data
    AI_App-->>User: "The file contains the following settings..."
```

---

💡 **Next Step**: Now that you've mastered the protocol's architecture, see how to implement it in the **[Practical Guide](./03-guide.md)**.
