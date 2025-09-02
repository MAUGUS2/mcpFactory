# 🤝 Contributing to MCP Factory

Thank you for considering contributing to MCP Factory! This document provides guidelines for contributing to the project.

## 📋 Como Contribuir

### 1. Fork e Clone

```bash
# Fork o repositório no GitHub
# Clone seu fork
git clone https://github.com/seu-usuario/mcpFactory.git
cd mcpFactory
```

### 2. Configure o Ambiente

```bash
# Crie um ambiente virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instale as dependências de desenvolvimento
pip install -e ".[dev]"
```

### 3. Crie uma Branch

```bash
git checkout -b feature/minha-nova-funcionalidade
```

### 4. Faça suas Alterações

- Siga o estilo de código existente
- Adicione testes para novas funcionalidades
- Atualize a documentação conforme necessário

### 5. Execute os Testes

```bash
# Executar todos os testes
pytest

# Com cobertura
pytest --cov=src

# Verificar estilo de código
black src tests
ruff check src tests
```

### 6. Commit e Push

```bash
git add .
git commit -m "feat: adiciona nova funcionalidade X"
git push origin feature/minha-nova-funcionalidade
```

### 7. Abra um Pull Request

- Descreva suas alterações claramente
- Referencie issues relacionadas
- Aguarde revisão

## 🏗️ Estrutura do Código

```
src/
├── servers/        # Implementações de servidores MCP
├── clients/        # Implementações de clientes MCP
└── utils/          # Utilidades compartilhadas
```

## 📝 Padrões de Código

### Python

- Use Black para formatação
- Use Ruff para linting
- Type hints são encorajados
- Docstrings no formato Google

### Commits

Seguimos Conventional Commits:
- `feat:` nova funcionalidade
- `fix:` correção de bug
- `docs:` documentação
- `test:` testes
- `refactor:` refatoração
- `chore:` tarefas de manutenção

## 🧪 Testes

- Todo código novo deve ter testes
- Mantenha cobertura acima de 80%
- Use pytest para testes
- Mock dependências externas

## 📚 Documentação

- Atualize README.md se necessário
- Adicione docstrings em funções públicas
- Crie exemplos para novas funcionalidades

## ❓ Dúvidas?

- Abra uma issue para discussão
- Entre em contato via discussions no GitHub

Obrigado por contribuir! 🎉 