# 📝 Exemplos Práticos: Códigos MCP

## 🎯 4 Implementações Prontas

```
📁 src/servers/ping_pong/
├── ⚡ server_pong_stdio_min.py      (48 linhas)
├── 📚 server_pong_stdio.py          (220 linhas) 
├── ⚡ server_pong_http_min.py       (69 linhas)
└── 📚 server_pong_http.py           (385 linhas)
```

---

## 📊 Comparação Visual

| | **⚡ MÍNIMA** | **📚 DIDÁTICA** |
|---|---|---|
| **🎯 Objetivo** | Template produção | Aprendizado completo |
| **📏 Tamanho** | 48-69 linhas | 220-385 linhas |
| **🛠️ Ferramentas** | 1 (ping) | 3 (ping + info + stats) |
| **📝 Logs** | ❌ Nenhum | ✅ Detalhados |
| **💬 Comentários** | ❌ Mínimos | ✅ Extensivos |
| **🏷️ Type Hints** | ❌ Removidos | ✅ Completos |

---

## 🔌 STDIO vs 🌐 HTTP

### **🔌 STDIO** (Process-based)
```python
# Características:
• Cliente inicia servidor (subprocess)
• Comunicação: stdin/stdout streams  
• Ideal: Desenvolvimento local
• Setup: Automático
```

### **🌐 HTTP** (Server-based)
```python
# Características:
• Servidor independente (porta 8080)
• Comunicação: HTTP requests/responses
• Ideal: Produção, múltiplos clientes
• Setup: Manual
```

---

## 🎯 Quando Usar

### **⚡ Versões Mínimas**
- ✅ **Produção** (performance máxima)
- ✅ **Templates** (base para projetos)
- ✅ **Referência rápida** (sintaxe limpa)

### **📚 Versões Didáticas**  
- ✅ **Aprendizado** (logs explicativos)
- ✅ **Debug** (rastreamento detalhado)
- ✅ **Demonstrações** (múltiplas ferramentas)

---

## 🚀 Como Testar

### **1. STDIO Mínima**
```bash
uv run python src/servers/ping_pong/server_pong_stdio_min.py
```

### **2. STDIO Didática**
```bash
uv run python src/servers/ping_pong/server_pong_stdio.py
```

### **3. HTTP Mínima**
```bash
uv run python src/servers/ping_pong/server_pong_http_min.py
# Acesse: http://localhost:8080
```

### **4. HTTP Didática**
```bash
uv run python src/servers/ping_pong/server_pong_http.py
# Acesse: http://localhost:8080
```

---

## 📋 Estrutura dos Códigos

### **⚡ Mínimas** - Template Básico
```python
import asyncio
from mcp.server import Server
from mcp.types import Tool, TextContent

app = Server("nome")
@app.list_tools()
@app.call_tool()
async def main():
asyncio.run(main())
```

### **📚 Didáticas** - Completas
```python
import asyncio, logging, datetime
from mcp.server import Server
from mcp.types import Tool, TextContent
from typing import Any

# + Logs detalhados
# + 3 ferramentas 
# + Comentários extensivos
# + Tratamento de erros
# + Estatísticas
```

---

## 🎉 Próximos Passos

1. **📖 Teste** as 4 versões
2. **🔍 Compare** logs e comportamentos  
3. **🏗️ Use** mínimas como templates
4. **📚 Estude** didáticas para entender detalhes

**🎯 Comece testando uma versão mínima para ver a estrutura básica!** 