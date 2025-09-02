# 📚 Conceitos Avançados do FastMCP

Depois de dominar a criação de ferramentas e o fluxo de depuração, você pode aprimorar seu servidor com os conceitos avançados do FastMCP. Este guia aborda recursos, prompts e a implementação do moderno transporte StreamableHTTP.

## Expondo Dados com `Resources`

Enquanto as `Tools` são ações (verbos), os `Resources` são dados (substantivos). Eles permitem que um cliente consulte o estado ou a configuração do seu servidor de forma padronizada.

### Como Usar

Use o decorador `@server.resource` em uma função que retorna dados. O FastMCP se encarregará de serializar o objeto de retorno (como um Pydantic model ou um dicionário) em JSON.

```python
from fastmcp import McpServer
from pydantic import BaseModel

server = McpServer()

# 1. Defina um modelo de dados (opcional, mas recomendado)
class ServerStats(BaseModel):
    version: str
    tools_loaded: int
    uptime_seconds: float

# 2. Crie uma função que retorna esse modelo
stats_data = ServerStats(version="1.0.0", tools_loaded=5, uptime_seconds=3600.0)

# 3. Exponha a função como um Resource
@server.resource
async def server_statistics() -> ServerStats:
    """Retorna estatísticas de tempo de execução do servidor."""
    # Em um caso real, você calcularia esses dados dinamicamente
    return stats_data
```

Um cliente MCP pode agora consultar `server_statistics` para obter um objeto JSON estruturado com as estatísticas do servidor.

## Guiando a IA com `Prompts`

Os `Prompts` são templates de texto que você pode fornecer para guiar o comportamento de um LLM ao interagir com seu servidor. Eles servem como um "manual de instruções" para a IA.

### Como Usar

Use o decorador `@server.prompt`. A função deve retornar uma string, que será o conteúdo do prompt.

```python
@server.prompt
async def task_manager_persona() -> str:
    """Define a persona e as instruções para um LLM gerenciador de tarefas."""
    return (
        "Você é um assistente de gerenciamento de tarefas. Sua única função é "
        "ajudar o usuário a organizar suas tarefas usando as ferramentas disponíveis. "
        "Seja conciso e direto. Use as ferramentas `add_task`, `list_tasks`, e "
        "`complete_task` para cumprir os pedidos do usuário."
    )
```

Um cliente de IA pode carregar este prompt para configurar o "system prompt" do LLM antes de iniciar uma conversa.

## O Futuro do Transporte: `StreamableHTTP`

Como visto no guia de arquitetura, o `StreamableHTTP` é a evolução do transporte HTTP, combinando simplicidade e poder. O FastMCP suporta este modo.

### Implementando com FastMCP

A principal mudança ao usar StreamableHTTP é que toda a comunicação acontece em um **único endpoint**. O FastMCP simplifica isso com o método `server.run_streamable_http()`.

Veja um exemplo de como um servidor seria estruturado para usar este transporte:

```python
# servidor_streamable.py
import asyncio
from fastmcp import McpServer
from fastapi import FastAPI, Request, Response

# Use o FastAPI como o servidor web ASGI
app = FastAPI()
server = McpServer(name="servidor-streamable")

@server.tool
async def minha_ferramenta(param: str) -> str:
    return f"O parâmetro foi: {param}"

# 1. Crie um único endpoint que captura todas as requisições MCP
@app.post("/mcp/")
async def mcp_endpoint(request: Request) -> Response:
    # 2. Passe a requisição para o handler do FastMCP
    return await server.handle_streamable_http(request)

# 3. O ponto de entrada agora inicia o servidor FastAPI
if __name__ == "__main__":
    import uvicorn
    # Use o uvicorn para rodar a aplicação FastAPI
    uvicorn.run(app, host="0.0.0.0", port=8080)
```

**Analisando as mudanças:**
1.  **Framework Web:** Você usa um framework ASGI como o [FastAPI](https://fastapi.tiangolo.com/) para gerenciar as requisições web.
2.  **Endpoint Único:** Em vez de o FastMCP rodar seu próprio servidor, você define uma única rota (`/mcp/`) que delega todo o trabalho para o `server.handle_streamable_http()`.
3.  **Executor ASGI:** O servidor é iniciado com um executor padrão da indústria, como o `uvicorn`.

Esta abordagem oferece o máximo de flexibilidade e compatibilidade com a infraestrutura web moderna, sendo o caminho recomendado para aplicações em produção.

---

💡 **Conclusão**: Com `Resources`, `Prompts` e o suporte a `StreamableHTTP`, o FastMCP fornece todas as ferramentas necessárias para construir servidores MCP robustos, escaláveis e prontos para o futuro.
