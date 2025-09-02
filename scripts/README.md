# 🔧 MCP Inspector Script

Automação elegante para iniciar o MCP Inspector com o Knowledge Assistant.

## 🚀 Como Usar

```bash
./scripts/start-inspector.sh
```

## ✨ Features

- ✅ **Abre Chrome automaticamente** com token configurado
- ✅ **Verifica tudo**: servidor, Chrome, Inspector  
- ✅ **Interface ultra visual** com progresso detalhado
- ✅ **Instruções na tela** - mostra exatamente o que fazer
- ✅ **Zero configuração** - tudo automático
- ✅ **Error handling** elegante com mensagens claras

## 🎯 Solução Técnica

**Problema resolvido:** Inspector abria Safari automaticamente junto com outros browsers

**Solução elegante encontrada:**
```bash
export MCP_AUTO_OPEN_ENABLED=false
```

Esta variável oficial do Inspector previne a abertura automática indesejada do Safari.

## 🧪 Teste Rápido

```bash
# Terminal 1: Servidor
cd src/servers/knowledge_assistant && uv run python server.py

# Terminal 2: Inspector
./scripts/start-inspector.sh
```

**Resultado:** Chrome abre automaticamente, pronto para testar as 45 capabilities!

## 📊 45 MCP Capabilities Disponíveis

O Knowledge Assistant oferece o exemplo MCP mais completo:

- 🛠️ **17 Tools** - CRUD completo, gerenciamento, análise
- 📁 **7 Resources** - URIs knowledge:// com dados estruturados
- 💬 **6 Prompts** - Templates prontos para LLM
- 🎲 **6 Sampling** - LLM real via ctx.sample()
- 🔄 **3 Interactive** - Comunicação bidirecional
- 🌐 **5 External APIs** - Wikipedia, ArXiv, notícias

## 🔄 Fluxo de Execução

1. **Verifica servidor** - Confirma que está rodando em :8080
2. **Configura ambiente** - Define MCP_AUTO_OPEN_ENABLED=false
3. **Inicia Inspector** - Roda em background com logging
4. **Abre Chrome** - Com URL e token configurados
5. **Monitora** - Mostra status e aguarda testes

## 💡 Dicas

- O script detecta automaticamente se o servidor está rodando
- Chrome é o browser padrão para melhor compatibilidade
- Logs são salvos em `/tmp/mcp-inspector.log`
- Use Ctrl+C para parar o Inspector

## 🎉 Exemplo MCP mais completo disponível!

Este é o showcase definitivo de todas as capacidades do protocolo MCP.