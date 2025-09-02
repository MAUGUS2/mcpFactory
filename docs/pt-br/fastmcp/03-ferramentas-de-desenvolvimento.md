# 🛠️ Ferramentas de Desenvolvimento do FastMCP

O FastMCP vem com duas poderosas ferramentas de linha de comando que aceleram drasticamente o ciclo de desenvolvimento e depuração. Entender a diferença entre elas é fundamental para um fluxo de trabalho eficiente.

As duas ferramentas são:
- `fastmcp dev`: Para desenvolvimento e teste **interativo** com uma interface web.
- `fastmcp inspect`: Para **análise estática** e validação do seu servidor.

## Teste Interativo com `fastmcp dev`

Este é o seu principal companheiro durante o desenvolvimento. O modo `dev` inicia seu servidor e fornece uma interface web completa para testá-lo.

### Como Usar

Para iniciar o modo de desenvolvimento, execute:

```bash
# O comando 'dev' espera o caminho para o seu arquivo de servidor
uv run fastmcp dev seu_servidor.py
```

### O que Ele Faz

1.  **Inicia o Servidor:** Executa seu código de servidor em um processo gerenciado.
2.  **Interface Web:** Inicia um servidor web local (geralmente na porta 8000) e o abre no seu navegador.
3.  **Recarregamento Automático (Hot-Reload):** Monitora seus arquivos de código. Sempre que você salva uma alteração, o servidor é reiniciado automaticamente com o novo código.

### A Interface Visual

A interface web do modo `dev` permite:

- **Visualizar Ferramentas:** Lista todas as `Tools`, `Resources` e `Prompts` que seu servidor expõe.
- **Executar Ferramentas:** Para cada ferramenta, ele gera um formulário onde você pode inserir os argumentos.
- **Ver Resultados:** Ao executar uma ferramenta, a resposta JSON bruta do servidor é exibida, permitindo que você verifique se o resultado está correto.

> **Quando usar `dev`?**
> Use-o 99% do tempo durante o desenvolvimento ativo. É a maneira mais rápida de testar visualmente cada mudança que você faz no código.

## Análise Estática com `fastmcp inspect`

O modo `inspect` é diferente: ele não executa seu servidor de forma interativa. Em vez disso, ele faz uma análise estática do seu código para validar a implementação do MCP.

### Como Usar

```bash
# O comando 'inspect' também espera o caminho para o arquivo
uv run fastmcp inspect seu_servidor.py
```

### O que Ele Faz

1.  **Não Executa o Servidor:** Ele importa seu código, mas não o executa para receber conexões.
2.  **Analisa a Instância do Servidor:** Encontra sua instância do `McpServer` e inspeciona todas as ferramentas, recursos e prompts registrados.
3.  **Gera um Relatório:** Cria um arquivo `server-info.json` no seu diretório. Este arquivo contém uma representação detalhada de tudo o que seu servidor expõe, incluindo nomes de ferramentas, descrições (das docstrings) e os esquemas de entrada/saída (dos type hints).

### O Relatório `server-info.json`

Este arquivo é extremamente útil para:

- **Depuração de Esquemas:** Verificar se os tipos de dados e valores padrão foram inferidos corretamente.
- **Integração Contínua (CI/CD):** Você pode usar um script para executar `inspect` em um ambiente de CI para garantir que as mudanças no código não quebraram a definição do servidor.
- **Documentação Automática:** O JSON pode ser usado para gerar documentação de API automaticamente.

> **Quando usar `inspect`?**
> Use-o quando quiser uma "fotografia" da capacidade do seu servidor. É ideal para validação automatizada, pre-commit hooks e para entender como o FastMCP está interpretando seu código.

## Resumo: `dev` vs. `inspect`

| Característica | `fastmcp dev` | `fastmcp inspect` |
| :--- | :--- | :--- |
| **Propósito** | Teste Interativo | Análise Estática |
| **Resultado** | Interface Web | Arquivo `server-info.json` |
| **Executa o Servidor?** | ✅ Sim | ❌ Não |
| **Uso Principal** | Desenvolvimento Ativo | Validação e CI/CD |

---

💡 **Próximo Passo**: Agora que você sabe como desenvolver e depurar, vamos explorar tópicos mais avançados. Siga para o guia de **[Conceitos Avançados](./04-conceitos-avancados.md)**.
