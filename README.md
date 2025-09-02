# 🏭 MCP Factory

> **Complete MCP Development Foundation** - Production-ready servers, templates, and tools for Model Context Protocol development

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-1.13+-green.svg)](https://modelcontextprotocol.io)
[![FastMCP](https://img.shields.io/badge/FastMCP-2.0-purple.svg)](#)
[![Two-Way](https://img.shields.io/badge/Communication-Bidirectional-brightgreen.svg)](#)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎯 What is MCP Factory?

**MCP Factory** is the most comprehensive foundation for MCP development, featuring production-ready servers, bidirectional communication, real LLM sampling, and everything you need to build advanced AI integrations.

```mermaid
graph LR
    A[🎯 Basic MCP] --> B[🚀 FastMCP 2.0]
    B --> C[🔄 Two-Way Communication] 
    C --> D[🌟 Knowledge Assistant]
    D --> E[🏭 Production Ready]
    
    style E fill:#e8f5e8,stroke:#4caf50,stroke-width:2px
```

**🌟 Highlight**: Our **Knowledge Assistant** server showcases **45 MCP capabilities** including real LLM sampling, bidirectional communication, and external API integration.

---

## 🚀 Quick Start

### ⚡ **Try the Knowledge Assistant** (Recommended)

```bash
# 1. Clone and setup
git clone https://github.com/your-username/mcpFactory.git
cd mcpFactory

# 2. Install UV (modern Python package manager)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 3. Run the Knowledge Assistant server
cd src/servers/knowledge_assistant
uv sync
uv run python server.py

# 4. Launch Inspector (new terminal)
cd ../../..
./scripts/start-inspector.sh
```

**🎉 Result**: Chrome opens automatically with the MCP Inspector connected to a server with **45 capabilities**!

### 🧪 **Test the Power**

1. **Connect**: Inspector auto-connects to `http://127.0.0.1:8080/mcp/`
2. **Explore**: Run `get_server_info()` to see all 45 capabilities
3. **Try Two-Way**: Execute `ask_question()` - the server will ask YOU questions!
4. **Real LLM**: Test `generate_summary()` - uses actual LLM via `ctx.sample()`

---

## 📊 What's Inside?

### 🌟 **Knowledge Assistant** - The Crown Jewel
```
🧠 Knowledge Assistant (45 MCP Capabilities)
├── 🛠️  17 Tools      → CRUD, management, analysis  
├── 📁  7 Resources   → URI-based data access
├── 💬  6 Prompts     → LLM templates
├── 🎲  6 Sampling    → Real LLM via ctx.sample()
├── 🔄  3 Interactive → Two-way communication
└── 🌐  5 External    → Wikipedia, ArXiv, news APIs
```

### 🏗️ **Complete Server Collection**
| Server | Purpose | Complexity | Features |
|--------|---------|------------|----------|
| `hello_world` | Basic MCP example | ⭐ Simple | Tools, Resources |
| `ping_pong` | Communication patterns | ⭐⭐ Medium | Pure MCP vs FastMCP |
| `two_way` | Bidirectional chat | ⭐⭐⭐ Advanced | Interactive surveys |
| `knowledge_assistant` | Complete showcase | ⭐⭐⭐⭐⭐ Expert | All MCP features |
| `debug` | Development tools | ⭐⭐ Medium | Debugging utilities |

---

## 🏗️ Project Structure

```
📁 mcpFactory/
├── 📚 docs/                    # Comprehensive documentation
│   ├── en-us/                  # English guides
│   │   ├── 01-concepts.md      # MCP fundamentals
│   │   ├── 02-architecture.md  # Technical deep dive
│   │   ├── 03-guide.md         # Implementation guide
│   │   ├── fastmcp/            # FastMCP framework guides
│   │   │   ├── 01-introduction.md
│   │   │   ├── 02-quickstart.md
│   │   │   ├── 03-development-tools.md
│   │   │   └── 04-advanced-concepts.md
│   │   └── two-way/            # Two-way communication guides
│   │       ├── 01-fundamental-concepts.md
│   │       ├── 02-quick-start.md
│   │       ├── 03-understanding-existing-server.md
│   │       ├── 04-developing-new-mcp.md
│   │       ├── 05-multiple-clients.md
│   │       └── 06-practical-use-cases.md
│   └── pt-br/                  # Portuguese documentation (complete)
│       ├── 01-conceitos.md     # Conceitos fundamentais
│       ├── 02-arquitetura.md   # Arquitetura técnica
│       ├── 03-guia.md          # Guia de implementação
│       ├── 05-exemplos.md      # Exemplos práticos
│       ├── fastmcp/            # Guias do framework FastMCP
│       │   ├── 01-introducao.md
│       │   ├── 02-guia-rapido.md
│       │   ├── 03-ferramentas-de-desenvolvimento.md
│       │   └── 04-conceitos-avancados.md
│       └── two-way/            # Guias de comunicação bidirecional
│           ├── 01-conceitos-fundamentais.md
│           ├── 02-quick-start.md
│           ├── 03-entendendo-servidor-existente.md
│           ├── 04-desenvolvendo-novo-mcp.md
│           ├── 05-multiplos-clientes.md
│           └── 06-casos-de-uso-praticos.md
│
├── 🚀 src/servers/            # Production-ready MCP servers
│   ├── knowledge_assistant/    # 🌟 45 capabilities showcase
│   │   ├── server.py          # FastMCP 2.0 + real sampling
│   │   ├── core/              # Knowledge base & models
│   │   ├── modules/           # MCP feature modules  
│   │   └── data/              # Real sample data
│   ├── two_way/               # ⭐ Bidirectional communication
│   ├── hello_world/           # Basic MCP example
│   ├── ping_pong/             # Communication patterns
│   └── debug/                 # Development tools
│
├── 🛠️ templates/              # Ready-to-use templates
│   ├── starter.py             # Basic MCP server template
│   ├── interactive.py         # Two-way communication template
│   └── production.py          # Enterprise-grade template
│
├── 🔧 scripts/                # Development tools
│   └── start-inspector.sh     # One-click Inspector launcher
│
└── 📋 Project files
    ├── pyproject.toml          # UV/Python configuration
    ├── uv.lock                 # Dependency lock file
    ├── CHANGELOG.md            # Version history
    ├── CONTRIBUTING.md         # Contribution guide
    └── ROADMAP.md              # Future plans
```

---

## ✨ Key Features

### 🔄 **Bidirectional Communication**
Traditional MCP is one-way. We've implemented **true two-way communication**:

```mermaid
graph LR
    subgraph "❌ Traditional MCP"
        A1[Client] -->|Question| B1[Server]
        B1 -->|Response| A1
    end
    
    subgraph "✅ Two-Way MCP"  
        A2[Client] -->|"Analyze code"| B2[Server]
        B2 -->|"What type of analysis?"| A2
        A2 -->|"Security"| B2
        B2 -->|"Found 3 vulnerabilities"| A2
    end
    
    style B2 fill:#e8f5e8
```

### 🧠 **Real LLM Sampling** (FastMCP 2.0)
```python
@server.tool()
async def generate_summary(topic: str, ctx: Context = None) -> dict:
    """Generate real summaries using client's LLM via ctx.sample()"""
    result = await ctx.sample(
        prompt=f"Summarize: {topic}",
        max_tokens=400,
        model_preferences={
            "intelligence_priority": 0.8,
            "speed_priority": 0.5,
            "cost_priority": 0.2
        }
    )
    return {"summary": result.text, "model": result.model}
```

### 🏭 **Production Architecture**
- ✅ **FastMCP 2.0** with authentic sampling support
- ✅ **Pydantic v2** data validation 
- ✅ **Session Management** for multi-user scenarios
- ✅ **External API Integration** (Wikipedia, ArXiv, news)
- ✅ **Error Handling** with graceful degradation
- ✅ **Comprehensive Testing** - all capabilities verified

### 🛠️ **Development Tools**
- 🎯 **One-Click Inspector** - Auto-launches Chrome with configuration
- 📊 **Advanced Logging** - Detailed debugging information
- 🔧 **Hot Reload** - Development mode with auto-restart
- 📚 **Visual Documentation** - Mermaid diagrams and guides

---

## 🎮 Use Cases & Examples

### 🔍 **What You Can Build**

```mermaid
mindmap
  root((MCP Factory))
    Production Systems
      Knowledge Management
      Document Processing  
      Code Analysis
      Data Integration
    Interactive Tools
      Smart Surveys
      Contextual Assistants
      Educational Platforms
      Customer Support
    Enterprise Solutions
      Multi-user Systems
      Session Management
      API Orchestration
      Workflow Automation
```

### 📈 **Real-World Applications**
- **📚 Knowledge Management**: Smart document retrieval with context
- **💻 Code Assistant**: Interactive code analysis and suggestions  
- **🎓 Educational Tools**: Adaptive learning with two-way feedback
- **🏢 Enterprise Integration**: Multi-system orchestration via MCP
- **🤖 AI Workflows**: Complex multi-step AI interactions

---

## 🌟 Why Choose MCP Factory?

### 🚀 **Accelerated Development**
- **Complete Foundation**: All MCP patterns in one place
- **Production Templates**: Enterprise-ready starting points
- **Proven Architecture**: Battle-tested designs
- **Rich Examples**: From basic to advanced implementations

### 📚 **Educational Excellence**
- **Progressive Learning**: From hello_world to knowledge_assistant
- **Visual Documentation**: Mermaid diagrams and flowcharts
- **Best Practices**: Industry-standard patterns
- **Troubleshooting Guides**: Common issues solved

### 🔧 **Developer Experience**
- **Modern Tooling**: UV package manager, FastMCP 2.0
- **One-Click Setup**: Automated Inspector configuration
- **Hot Reload**: Development mode for rapid iteration
- **Comprehensive Testing**: Confidence in your implementations

---

## 🚀 Advanced Usage

### 🔄 **Two-Way Communication Server**
```bash
# Run bidirectional server
cd src/servers/two_way
uv run python server.py

# Test interactive features
# → start_survey: Begins interactive conversation
# → The server asks YOU questions!
```

### 🧠 **Knowledge Assistant with Real LLM**
```bash
# Full-featured server with 45 capabilities
cd src/servers/knowledge_assistant  
uv run python server.py

# Try these amazing features:
# → generate_summary: Real LLM summarization
# → search_knowledge: RAG-like knowledge retrieval
# → fetch_wikipedia: External API integration
# → ask_question: Interactive Q&A sessions
```

### 🏭 **Production Deployment**
```bash
# Use enterprise template
cp templates/production.py my_server.py

# Customize for your needs
# → Session management included
# → Error handling built-in  
# → External API patterns ready
# → Multi-user support enabled
```

---

## 📖 Documentation

### 🎯 **Quick References**
- **[🚀 Getting Started](docs/en-us/03-guide.md)** - Step-by-step implementation
- **[🏗️ Architecture](docs/en-us/02-architecture.md)** - Technical deep dive
- **[💡 Concepts](docs/en-us/01-concepts.md)** - MCP fundamentals
- **[🌟 Examples](docs/pt-br/05-exemplos.md)** - Practical examples

### 🎯 **Specialized Guides**
- **[⚡ FastMCP Framework](docs/en-us/fastmcp/)** - Modern MCP development
- **[🔄 Two-Way Communication](docs/en-us/two-way/)** - Bidirectional patterns
- **[🧠 Knowledge Assistant](src/servers/knowledge_assistant/README.md)** - Complete showcase

### 📚 **Complete Documentation Map**

| Section | English | Portuguese | Focus |
|---------|---------|------------|-------|
| **Core Concepts** | [en-us/01-concepts.md](docs/en-us/01-concepts.md) | [pt-br/01-conceitos.md](docs/pt-br/01-conceitos.md) | MCP fundamentals |
| **Architecture** | [en-us/02-architecture.md](docs/en-us/02-architecture.md) | [pt-br/02-arquitetura.md](docs/pt-br/02-arquitetura.md) | Technical design |
| **Implementation** | [en-us/03-guide.md](docs/en-us/03-guide.md) | [pt-br/03-guia.md](docs/pt-br/03-guia.md) | Step-by-step guide |
| **FastMCP Framework** | [en-us/fastmcp/](docs/en-us/fastmcp/) | [pt-br/fastmcp/](docs/pt-br/fastmcp/) | Modern development |
| **Two-Way Communication** | [en-us/two-way/](docs/en-us/two-way/) | [pt-br/two-way/](docs/pt-br/two-way/) | Bidirectional patterns |
| **Practical Examples** | - | [pt-br/05-exemplos.md](docs/pt-br/05-exemplos.md) | Real use cases |

### 🎯 **Documentation Highlights**
- **📖 Complete Coverage**: 24+ comprehensive guides
- **🌍 Bilingual**: English and Portuguese versions
- **📊 Visual Learning**: Mermaid diagrams and flowcharts  
- **🚀 Progressive Complexity**: From hello_world to production systems
- **💡 Best Practices**: Industry-standard implementation patterns

---

## 🤝 Contributing

We welcome contributions! MCP Factory is designed to be the definitive foundation for MCP development.

### 🎯 **Areas for Contribution**
- 🌟 **New server examples** for different use cases
- 📚 **Documentation improvements** and translations
- 🔧 **Development tooling** enhancements
- 🧪 **Testing and validation** improvements
- 🏭 **Production templates** for various scenarios

### 📝 **Getting Started**
1. Fork the repository
2. Check out our [Contributing Guide](CONTRIBUTING.md)
3. Join discussions in issues and PRs
4. Help us build the best MCP foundation!

---

## 📞 Support & Community

### 🐛 **Common Issues & Solutions**

| Issue | Solution |
|-------|----------|
| **CORS errors** | Use Chrome/Firefox (not Safari) |
| **Port already in use** | Change port in server config |
| **Inspector won't connect** | Run `./scripts/start-inspector.sh` |
| **Dependencies missing** | Run `uv sync` in project directory |

### 💬 **Getting Help**
1. **📖 Check Documentation**: 90% of questions are answered in our guides
2. **🔍 Search Issues**: Many problems have been solved before  
3. **📋 Follow Examples**: Step-by-step implementations available
4. **🎯 Start Simple**: Begin with hello_world, progress to complex examples

---

## 🏆 Project Impact

> **MCP Factory** consolidates the complete MCP ecosystem into a structured foundation, enabling rapid development of production-ready AI integrations.

```mermaid
graph TD
    A[🏗️ Complete Foundation] --> E[🚀 Rapid Development]
    B[🔧 Production Templates] --> E
    C[💡 Proven Patterns] --> E  
    D[📚 Rich Documentation] --> E
    
    E --> F[🌟 Your Success]
    
    style F fill:#e8f5e8,stroke:#4caf50,stroke-width:3px
```

### 🎯 **Foundation Benefits**
- **⚡ 10x Faster Development**: Skip boilerplate, start with working code
- **🏭 Production Ready**: Enterprise patterns built-in
- **🧠 Educational Value**: Learn MCP through progressive examples
- **🔄 Future Proof**: Cutting-edge features like bidirectional communication

---

## 📄 License

MIT License - Use freely in your projects! See [LICENSE](LICENSE) for details.

---

⭐ **Star this repo** if MCP Factory accelerates your AI development!

🔧 **Start building**: Clone, run `./scripts/start-inspector.sh`, and explore our 45-capability Knowledge Assistant!