# ⚡ Guia Rápido do FastMCP

Este guia prático mostrará como instalar o FastMCP e criar um servidor funcional em questão de minutos. O objetivo é ir do zero a um servidor testável o mais rápido possível.

## 1. Instalação

Primeiro, adicione o `fastmcp` ao seu ambiente Python usando `uv`:

```bash
# O `uv pip install` adiciona a dependência ao seu ambiente virtual
uv pip install fastmcp
```

Isso instalará o framework e todas as suas dependências, incluindo o Pydantic para validação de dados.

## 2. Criando o Servidor Mínimo

O FastMCP brilha pela sua simplicidade. Crie um arquivo, por exemplo, `meu_servidor.py`, com o seguinte código:

```python
# meu_servidor.py
import asyncio
from fastmcp import McpServer

# 1. Crie uma instância do servidor
# O nome é opcional, mas recomendado para identificação.
server = McpServer(name="meu-primeiro-servidor")

# 2. Defina uma ferramenta com o decorador @server.tool
@server.tool
async def saudacao(nome: str) -> str:
    """Retorna uma saudação personalizada.
    A docstring é usada como a descrição da ferramenta.
    """
    return f"Olá, {nome}! Bem-vindo ao FastMCP."

# 3. Ponto de entrada para executar o servidor
async def main():
    await server.run_async()

if __name__ == "__main__":
    # Por padrão, o servidor é executado usando o transporte STDIO
    asyncio.run(main())
```

**Analisando o código:**
- **`from fastmcp import McpServer`**: Importamos a classe principal do framework.
- **`server = McpServer(...)`**: Criamos a instância do nosso servidor.
- **`@server.tool`**: Este simples decorador é tudo o que é necessário para expor a função `saudacao` como uma ferramenta MCP. O FastMCP usa as anotações de tipo (`nome: str`, `-> str`) e a docstring para gerar o esquema e a descrição da ferramenta automaticamente.
- **`server.run_async()`**: Inicia o servidor e o mantém aguardando por conexões.

## 3. Testando o Servidor

Com o servidor codificado, a maneira mais fácil e interativa de testá-lo é usando o modo de desenvolvimento do FastMCP, que fornece uma interface web visual.

Abra seu terminal e execute o seguinte comando:

```bash
# Use 'uv run' para executar o comando 'fastmcp' do pacote instalado
uv run fastmcp dev meu_servidor.py
```

Este comando fará duas coisas:
1.  Iniciará o seu `meu_servidor.py` em modo de desenvolvimento, com recarregamento automático (hot-reload).
2.  Fornecerá um link para uma interface web de desenvolvimento que ele abrirá no seu navegador.

Nesta interface, você poderá ver sua ferramenta `saudacao`, preencher o argumento `nome` em um formulário e ver a resposta do servidor em tempo real.

## 🎉 Parabéns!

Você acabou de criar e testar um servidor MCP funcional usando o FastMCP. Você não precisou escrever nenhum código de parsing de JSON, gerenciar processos ou construir uma interface de teste — o framework cuidou de tudo.

---

💡 **Próximo Passo**: Agora que você teve uma experiência visual, vamos entender as duas principais ferramentas de desenvolvimento do FastMCP. Siga para o **[Guia de Ferramentas de Desenvolvimento](./03-ferramentas-de-desenvolvimento.md)**.
