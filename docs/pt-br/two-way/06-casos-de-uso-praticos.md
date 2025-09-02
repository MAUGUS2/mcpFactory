# 💡 Casos de Uso Práticos

> **Exemplos funcionais** integrados ao template - não apenas teoria, mas código que você pode usar imediatamente

## 🎯 O que você vai encontrar aqui

✅ **Casos de uso integrados** - Já funcionam no template existente  
✅ **Exemplos progressivos** - Do simples ao complexo  
✅ **Cenários reais** - Problemas que você já enfrentou  
✅ **Copy & Paste Ready** - Código pronto para usar  

---

## 🔥 Casos Já Implementados no Template

O `template_fastmcp_complete.py` já inclui exemplos funcionais. Vamos explorá-los:

### 1. 📋 **Interactive Survey (Survey Interativo)**
**Já funciona** - Teste agora mesmo!

```bash
# Execute o template
cd templates/
python template_fastmcp_complete.py

# No Inspector:
Tool: start_survey
Parameters: {"session_id": "user_123"}
```

**O que demonstra:**
- ✅ Session management
- ✅ Conversação multi-step  
- ✅ Validação de respostas
- ✅ Persistência de dados

**Fluxo real:**
1. **Start** → "What's your name?"
2. **Answer** → "How many years of experience do you have?"  
3. **Answer** → "What's your role?"
4. **Answer** → "Any additional comments?"
5. **Complete** → Summary with all responses

---

## 🚀 Expansões Simples do Survey

### 2. 🎯 **Survey Personalizado por Área**

Modifique o survey existente para diferentes contextos:

```python
# No template, adicione estas variações:

@server.tool()
async def tech_interview_survey(session_id: str, response: str = None) -> str:
    """Technical interview survey - already in template, just customize questions"""
    
    # Use a mesma base do survey, mas mude as perguntas:
    questions = [
        "What programming languages do you know best?",
        "How many years of experience with Python?", 
        "What's your biggest technical challenge?",
        "Preferred development environment?",
        "Experience with databases?"
    ]
    
    # Resto usa a mesma lógica do survey original
    return await handle_survey_flow(session_id, questions, response)
```

### 3. 🏥 **Survey de Feedback de Produto**

```python
@server.tool()  
async def product_feedback_survey(session_id: str, response: str = None) -> str:
    """Product feedback survey using existing survey infrastructure"""
    
    questions = [
        "How did you discover our product?",
        "Rate your satisfaction (1-10)",
        "What feature do you use most?", 
        "What would you improve?",
        "Would you recommend us? Why?"
    ]
    
    return await handle_survey_flow(session_id, questions, response)
```

---

## 🛠️ Casos de Uso Baseados nas Tools Existentes

### 4. 📊 **Data Processor Inteligente**
**Baseado em:** `example_validation_tool`

```python
# Expanda a tool de validação existente:
@server.tool()
async def smart_data_processor(session_id: str, data_file: str, response: str = None) -> str:
    """Smart data processor that asks what you want to do with the data"""
    
    session = initialize_session(session_id)
    
    if "file_analyzed" not in session["data"]:
        # Simula análise do arquivo
        file_info = {
            "rows": 1500,
            "columns": 8, 
            "types": ["text", "numbers", "dates"],
            "size": "2.3MB"
        }
        session["data"]["file_info"] = file_info
        
        return server.ask_user(
            session_id,
            f"📊 Analyzed {data_file}:\n" +
            f"   • {file_info['rows']} rows, {file_info['columns']} columns\n" +
            f"   • Size: {file_info['size']}\n\n" +
            f"❓ What would you like to do?\n" +
            f"1️⃣ Clean and validate data\n" +  
            f"2️⃣ Generate summary report\n" +
            f"3️⃣ Export filtered data\n" +
            f"4️⃣ Find patterns and insights"
        )
    
    # Processa baseado na escolha do usuário...
    # (usa a mesma lógica de validação que já existe no template)
```

### 5. 🔍 **Code Analyzer Conversacional**  
**Baseado em:** `example_external_api_tool`

```python
# Expanda a tool de API externa:
@server.tool()
async def conversational_code_analyzer(session_id: str, code_snippet: str, response: str = None) -> str:
    """Code analyzer that asks what you want to focus on"""
    
    session = initialize_session(session_id)
    
    if "analysis_ready" not in session["data"]:
        # Análise básica (simula análise real)
        analysis = {
            "lines": len(code_snippet.split('\n')),
            "functions": code_snippet.count('def '),
            "classes": code_snippet.count('class '),
            "language": "Python" if 'def ' in code_snippet else "Unknown"
        }
        session["data"]["analysis"] = analysis
        
        return server.ask_user(
            session_id,
            f"🔍 Code Analysis for {analysis['language']}:\n" +
            f"   • {analysis['lines']} lines\n" +
            f"   • {analysis['functions']} functions  \n" +
            f"   • {analysis['classes']} classes\n\n" +
            f"❓ What type of analysis do you need?\n" +
            f"1️⃣ Security vulnerabilities\n" +
            f"2️⃣ Performance optimization\n" +
            f"3️⃣ Code quality & style\n" +
            f"4️⃣ Suggest improvements"
        )
    
    # Resto da lógica usando as ferramentas já existentes...
```

---

## 🎮 Como Testar os Casos Existentes

### 📋 **Survey Completo (5 minutos)**

```bash
# 1. Execute o template
cd /Users/maugus/Projects/mcpFactory/templates
python template_fastmcp_complete.py

# 2. Abra Inspector  
cd /Users/maugus/Projects/mcpFactory
./scripts/start-inspector.sh

# 3. Conecte: Streamable HTTP -> http://127.0.0.1:8080/mcp/

# 4. Execute tools em sequência:
```

**Sequência de teste:**
1. `start_survey` → `{"session_id": "test_user"}`
2. `answer_question` → `{"session_id": "test_user", "response": "João"}`  
3. `answer_question` → `{"session_id": "test_user", "response": "5 years"}`
4. `answer_question` → `{"session_id": "test_user", "response": "Developer"}`
5. `get_survey_results` → `{"session_id": "test_user"}`

### 🔧 **Validation Tool (Pronto para usar)**

```bash
# No Inspector:
Tool: example_validation_tool
Parameters: {
  "data": "john@email.com",
  "validation_type": "email"
}

# Retorna: ✅ Valid email format
```

### 🌐 **External API Tool (Funcional)**

```bash
# No Inspector:
Tool: example_external_api_tool
Parameters: {}

# Simula chamada de API real com dados estruturados
```

---

## 📈 Roadmap de Casos de Uso

### 🎯 **Já Funcionam (Template Atual)**
- ✅ Interactive Survey System
- ✅ Data Validation Tools  
- ✅ External API Integration
- ✅ Session Management Demo
- ✅ Error Handling Examples

### 🔮 **Próximas Expansões**
- [ ] File Manager Assistant (baseado no survey)
- [ ] Weather API with Smart Questions (baseado na API tool)
- [ ] Smart Note Organizer (baseado na validation)
- [ ] Code Review Assistant (expansão do analyzer)

---

## 🎓 Lições Práticas

### 💡 **Do Template Real**

| **Funcionalidade** | **Onde Está** | **Como Expandir** |
|-------------------|---------------|-------------------|
| **Session Management** | `initialize_session()` | Adaptar para qualquer caso de uso |
| **Two-Way Flow** | Survey tools | Usar padrão pergunta→resposta→ação |
| **Validation** | `example_validation_tool` | Adicionar novos tipos de validação |
| **API Integration** | `example_external_api_tool` | Conectar APIs reais |

### 🔧 **Padrões Funcionais**

```python
# Padrão 1: Inicialização de Session
session = initialize_session(user_id)
if "step" not in session["data"]:
    session["data"]["step"] = 1

# Padrão 2: Pergunta Two-Way
return server.ask_user(user_id, "Question here")

# Padrão 3: Validação e Próximo Step  
if response.lower() in ["yes", "sim"]:
    session["data"]["step"] += 1
    
# Padrão 4: Cleanup ao Final
clear_session(user_id)
```

---

## 🚀 Próximos Passos

### 🛠️ **Quer testar agora?**
➡️ **Execute o template** - Casos funcionais já estão lá!

### 🔧 **Quer personalizar?**  
➡️ **[Template Completo](../../templates/template_fastmcp_complete.py)** - Modifique as tools existentes

### 📚 **Quer entender melhor?**
➡️ **[Entendendo o Servidor](03-entendendo-servidor-existente.md)** - Como funcionam as tools

### 🏗️ **Quer criar do zero?**
➡️ **[Desenvolvendo Novo MCP](04-desenvolvendo-novo-mcp.md)** - Tutorial completo

---

## 🎯 Resumo

```mermaid
graph TD
    A[Template Atual] --> B[Survey System ✅]
    A --> C[Validation Tools ✅]  
    A --> D[API Integration ✅]
    A --> E[Session Management ✅]
    
    B --> F[Expansões Simples]
    C --> G[Novos Validators] 
    D --> H[APIs Reais]
    E --> I[Casos Complexos]
    
    style B fill:#e8f5e8
    style C fill:#e8f5e8
    style D fill:#e8f5e8
    style E fill:#e8f5e8
```

> 💡 **O template já tem casos de uso funcionais!** Use-os como base para suas próprias implementações.