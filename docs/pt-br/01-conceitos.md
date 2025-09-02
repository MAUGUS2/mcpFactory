# 📚 Conceitos Básicos do MCP

## 🎯 O que é o Model Context Protocol?

O **Model Context Protocol (MCP)** é um padrão aberto desenvolvido pela Anthropic que resolve um problema fundamental: como conectar modelos de IA com o mundo exterior de forma padronizada e segura.

### 📊 O Problema que o MCP Resolve

Antes do MCP, a integração de um LLM com ferramentas externas era complexa e proprietária. Cada conexão exigia um adaptador customizado, resultando em um ecossistema fragmentado.

O MCP introduz uma camada de abstração universal, simplificando a comunicação.

```
LLM → MCP Client → Protocolo Universal → Servidor MCP (Ferramenta A)
                                      → Servidor MCP (Ferramenta B)
                                      → Servidor MCP (Ferramenta C)
```

## 🔧 Componentes Principais

Os quatro pilares do MCP formam uma arquitetura robusta e desacoplada.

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
    subgraph "Ambiente do Usuário"
        A["Aplicação de IA / Host"]
    end

    subgraph "Protocolo MCP"
        B["MCP Client"]
        C["MCP Server"]
    end

    subgraph "Mundo Externo"
        D["Sistema de Arquivos"]
        E["APIs (GitHub, etc)"]
        F["Banco de Dados"]
    end

    A -- Gerencia --> B
    B -- Comunicação JSON-RPC --> C
    C -- Acessa --> D
    C -- Acessa --> E
    C -- Acessa --> F
```

- **Host (Aplicação de IA):** A aplicação que utiliza o LLM (ex: Claude, Cursor). Gerencia os clientes e a segurança.
- **Client (Cliente MCP):** O componente que implementa o protocolo para se comunicar com um servidor.
- **Server (Servidor MCP):** Expõe ferramentas e dados de uma fonte específica (arquivos, APIs, etc.).
- **Protocolo:** A especificação baseada em JSON-RPC que padroniza as mensagens.

## 🌟 Vantagens do MCP

O MCP oferece benefícios claros tanto para quem desenvolve as ferramentas quanto para quem as utiliza.

| Para Desenvolvedores 👨‍💻 | Para Usuários 👤 |
| :--- | :--- |
| ✅ **Integração Única** | ✅ **Contexto Relevante e Atualizado** |
| ✅ **Descoberta Dinâmica de Ferramentas** | ✅ **Segurança e Controle Granular** |
| ✅ **Validação Estruturada de Dados** | ✅ **Flexibilidade para Adicionar Ferramentas** |

## 🔐 Segurança no MCP

A segurança é um pilar fundamental, implementada através de múltiplas camadas:

- 🔑 **Autenticação OAuth 2.1:** Garante que apenas clientes autorizados acessem recursos protegidos.
- 👤 **Isolamento por Usuário:** Cada usuário opera em uma sessão isolada, prevenindo vazamento de dados.
- 🛡️ **Controle de Permissões:** Os servidores podem definir e validar permissões para cada ação ou recurso.
- 📜 **Auditoria:** Todas as operações podem ser registradas, criando um rastro claro de atividades.

## 🚀 Exemplo Prático

Veja como uma ferramenta para ler arquivos é exposta através de um servidor MCP:

```python
# Servidor MCP que expõe uma ferramenta para ler arquivos
@server.tool()
async def read_file(path: str) -> str:
    """Lê o conteúdo de um arquivo de forma segura."""
    # O servidor sempre valida se o caminho é permitido
    if not is_safe_path(path):
        raise PermissionError(f"Acesso ao caminho '{path}' negado.")
    
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()
```

A IA pode, então, utilizar essa ferramenta de forma natural e segura:
- **Usuário:** "Qual é o conteúdo do arquivo `config.json`?"
- **IA:** *(Usa a ferramenta `read_file`)* "O arquivo contém as seguintes configurações..."

## 🎓 Próximos Passos

Agora que você entende os conceitos básicos, vamos aprofundar:

- **[Arquitetura Detalhada](02-arquitetura.md):** Como os componentes se comunicam em detalhes.
- **[Tutorial Prático](03-tutorial.md):** Crie seu primeiro servidor MCP funcional.

---

💡 **Dica**: Pense no MCP como uma "API universal" para a IA. Ele padroniza como os modelos acessam o mundo exterior, tornando as integrações mais simples, seguras e escaláveis. 