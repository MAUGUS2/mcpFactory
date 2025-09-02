# 🏗️ Guia de Arquitetura MCP

Este guia detalha a arquitetura do Model Context Protocol (MCP), explicando seus componentes e como eles interagem. A estrutura segue uma ordem lógica, do conceito mais geral aos detalhes mais específicos, para construir um entendimento sólido do protocolo.

## 🏛️ O Modelo Cliente-Servidor

Na sua essência, o MCP opera em um modelo cliente-servidor desacoplado. O objetivo é padronizar a forma como uma aplicação de IA (o **Host**) consome ferramentas e dados externos (os **Servidores**).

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
    subgraph Host [Aplicação de IA]
        A[Claude / Cursor]
    end

    subgraph Protocolo
        B(MCP Client)
        C(MCP Server)
    end

    subgraph Ferramentas
        D[Sistema de Arquivos]
        E[APIs Externas]
        F[Bancos de Dados]
    end

    A -- Gerencia --> B
    B -- Comunicação Padronizada --> C
    C -- Expõe --> D
    C -- Expõe --> E
    C -- Expõe --> F
```

- **Host:** A aplicação que o usuário final utiliza (ex: um editor de código com IA, um assistente de desktop).
- **MCP Client:** Um componente dentro do Host que fala a "língua" MCP.
- **MCP Server:** Um processo independente que expõe um conjunto de ferramentas sobre uma fonte de dados específica (ex: um servidor para interagir com o Git, outro para acessar um banco de dados).

## 🚦 A Linguagem: Mensagens JSON-RPC

A "língua" que todos os componentes falam é o **JSON-RPC 2.0**. É um protocolo leve que define a estrutura das mensagens trocadas. Existem três tipos de mensagens:

- **➡️ Requisição (`Request`):** Uma pergunta ou um comando enviado do Cliente para o Servidor. Sempre espera uma resposta e tem um `id` para rastreamento.
  - *Exemplo: "Quais ferramentas você tem?" (`tools/list`)*

- **⬅️ Resposta (`Response`):** A contestação a uma Requisição, enviada pelo Servidor. Contém o mesmo `id` da pergunta original e um campo `result` (sucesso) ou `error` (falha).
  - *Exemplo: "Aqui está a lista de ferramentas."* 

- **💨 Notificação (`Notification`):** Uma mensagem informativa que não precisa de resposta. É como um aviso ou uma atualização de status. Não possui `id`.
  - *Exemplo: "O progresso da sua tarefa longa é de 50%." (`$/progress`)*

## 🚛 O Transporte: Como as Mensagens Viajam

O protocolo MCP é agnóstico ao transporte, mas a comunidade consolidou três abordagens principais, cada uma com um propósito claro, representando uma evolução natural do desenvolvimento para a produção.

| Aspecto | 🔌 STDIO | 🌐 HTTP/SSE | 🚀 StreamableHTTP |
| :--- | :--- | :--- | :--- |
| **Uso Ideal** | Desenvolvimento Local | Produção Web (Atual) | **Produção Web (Futuro)** |
| **Comunicação** | Streams (`stdin`/`stdout`) | Múltiplos Endpoints + SSE | **Endpoint Único** |
| **Streaming** | Bidirecional | Unidirecional (SSE) | **Bidirecional** |
| **Complexidade** | Baixa | Média | Baixa (no código) |
| **Infraestrutura** | Nenhuma | Requer suporte a SSE | **Compatível com tudo** |

### 1. **STDIO (Standard I/O)**
- **Como funciona:** O Cliente inicia o processo do Servidor e se comunica diretamente através dos canais de entrada e saída padrão.
- **Prós:** Simples, rápido para prototipar, sem necessidade de portas de rede.
- **Contras:** Limitado a um único cliente, difícil de gerenciar e escalar.

### 2. **HTTP/SSE (Server-Sent Events)**
- **Como funciona:** O Servidor opera como um servidor web padrão, com múltiplos endpoints (ex: `/mcp/tools/list`, `/mcp/tools/call`). Para notificações, o cliente mantém uma conexão aberta a um endpoint de streaming (SSE).
- **Prós:** Permite múltiplos clientes, familiar para desenvolvedores web.
- **Contras:** O streaming é apenas do servidor para o cliente. Pode ser complexo de gerenciar em infraestruturas com load balancers e proxies.

### 3. **StreamableHTTP (O Futuro)**
- **Como funciona:** A evolução do modelo HTTP. Toda a comunicação acontece em um **único endpoint** (ex: `POST /mcp/`). A conexão pode ser "promovida" para um stream bidirecional quando necessário, permitindo que tanto o cliente quanto o servidor enviem mensagens a qualquer momento.
- **Prós:** **O melhor dos dois mundos.** Simplicidade de um único endpoint, poder do streaming bidirecional e total compatibilidade com infraestruturas web modernas (load balancers, API gateways, etc.), tornando-o ideal para produção em larga escala.

## 🔄 O Diálogo: Ciclo de Vida da Conexão

Independentemente do transporte, uma conversa MCP típica segue três passos:

1.  **`initialize` (O Aperto de Mãos):** O Cliente se apresenta e ambos trocam suas capacidades.
2.  **`tools/list` (O Cardápio):** O Cliente pergunta quais ferramentas estão disponíveis.
3.  **`tools/call` (O Pedido):** O Cliente escolhe e executa uma ferramenta com os argumentos necessários.

## 🧰 O Vocabulário: Ferramentas, Recursos e Prompts

O "cardápio" de um servidor pode oferecer diferentes tipos de capacidades:

- **`Tools` 🔨:** Ações que o servidor pode executar (funções, como `read_file`).
- **`Resources` 📄:** Dados que o servidor pode fornecer (objetos, como a configuração atual).
- **`Prompts` 💬:** Templates de prompt que podem ser reutilizados pelo cliente.

## 🛡️ A Segurança: Protegendo a Comunicação

A segurança é um pilar do MCP, implementada em camadas:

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
    subgraph "Camadas de Segurança"
        direction LR
        A(Criptografia<br>HTTPS/TLS) --> B(Autenticação<br>OAuth 2.1)
        B --> C(Autorização<br>Validação de Permissões)
        C --> D(Isolamento<br>Sessões de Usuário)
    end
```

1.  **Criptografia:** Protege os dados em trânsito.
2.  **Autenticação:** Valida quem é o cliente.
3.  **Autorização:** Verifica o que o cliente tem permissão para fazer.
4.  **Isolamento:** Garante que um cliente não possa ver ou afetar os dados de outro.

## 📊 Resumo: Fluxo de Dados Completo

Este diagrama final une todos os conceitos, mostrando uma interação completa desde a pergunta do usuário até a resposta final da IA.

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
    participant User as 👤 Usuário
    participant AI_App as 🤖 App de IA
    participant MCP_Client as 🔌 Cliente MCP
    participant MCP_Server as 📡 Servidor MCP
    participant Resource as 📂 Recurso

    User->>AI_App: "Leia o arquivo config.json"
    AI_App->>MCP_Client: Identifica necessidade de ler arquivo
    MCP_Client->>MCP_Server: Requisição: tools/call("read_file", {path: "config.json"})
    MCP_Server->>MCP_Server: Valida permissões de acesso
    MCP_Server->>Resource: Acessa o arquivo no disco
    Resource-->>MCP_Server: Retorna o conteúdo do arquivo
    MCP_Server-->>MCP_Client: Resposta com sucesso (result)
    MCP_Client-->>AI_App: Entrega os dados do arquivo
    AI_App-->>User: "O arquivo contém as seguintes configurações..."
```

---

💡 **Próximo Passo**: Agora que você domina a arquitetura do protocolo, veja como implementá-la de forma prática no **[Guia Prático](03-guia.md)**.