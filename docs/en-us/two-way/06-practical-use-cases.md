# 💡 Practical Use Cases

> **Functional examples** integrated with the template - not just theory, but code you can use immediately

## 🎯 What you'll find here

✅ **Integrated use cases** - Already working in the existing template  
✅ **Progressive examples** - From simple to complex  
✅ **Real scenarios** - Problems you've already faced  
✅ **Copy & Paste Ready** - Ready-to-use code  

---

## 🔥 Cases Already Implemented in the Template

The `template_fastmcp_complete.py` already includes functional examples. Let's explore them:

### 1. 📋 **Interactive Survey**
**Already works** - Test it right now!

```bash
# Execute the template
cd templates/
python template_fastmcp_complete.py

# In Inspector:
Tool: start_survey
Parameters: {"session_id": "user_123"}
```

**What it demonstrates:**
- ✅ Session management
- ✅ Multi-step conversation  
- ✅ Response validation
- ✅ Data persistence

**Real flow:**
1. **Start** → "What's your name?"
2. **Answer** → "How many years of experience do you have?"  
3. **Answer** → "What's your role?"
4. **Answer** → "Any additional comments?"
5. **Complete** → Summary with all responses

---

## 🚀 Simple Extensions of the Survey

### 2. 🎯 **Custom Survey by Area**

Modify the existing survey for different contexts:

```python
# In the template, add these variations:

@server.tool()
async def tech_interview_survey(session_id: str, response: str = None) -> str:
    """Technical interview survey - already in template, just customize questions"""
    
    # Use the same survey base, but change the questions:
    questions = [
        "What programming languages do you know best?",
        "How many years of experience with Python?", 
        "What's your biggest technical challenge?",
        "Preferred development environment?",
        "Experience with databases?"
    ]
    
    # Rest uses the same logic as the original survey
    return await handle_survey_flow(session_id, questions, response)
```

### 3. 🏥 **Product Feedback Survey**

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

## 🛠️ Use Cases Based on Existing Tools

### 4. 📊 **Smart Data Processor**
**Based on:** `example_validation_tool`

```python
# Expand the existing validation tool:
@server.tool()
async def smart_data_processor(session_id: str, data_file: str, response: str = None) -> str:
    """Smart data processor that asks what you want to do with the data"""
    
    session = initialize_session(session_id)
    
    if "file_analyzed" not in session["data"]:
        # Simulate file analysis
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
    
    # Process based on user choice...
    # (uses the same validation logic that already exists in the template)
```

### 5. 🔍 **Conversational Code Analyzer**  
**Based on:** `example_external_api_tool`

```python
# Expand the external API tool:
@server.tool()
async def conversational_code_analyzer(session_id: str, code_snippet: str, response: str = None) -> str:
    """Code analyzer that asks what you want to focus on"""
    
    session = initialize_session(session_id)
    
    if "analysis_ready" not in session["data"]:
        # Basic analysis (simulate real analysis)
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
    
    # Rest of logic using existing tools...
```

---

## 🎮 How to Test Existing Cases

### 📋 **Complete Survey (5 minutes)**

```bash
# 1. Execute the template
cd /Users/maugus/Projects/mcpFactory/templates
python template_fastmcp_complete.py

# 2. Open Inspector  
cd /Users/maugus/Projects/mcpFactory
./scripts/start-inspector.sh

# 3. Connect: Streamable HTTP -> http://127.0.0.1:8080/mcp/

# 4. Execute tools in sequence:
```

**Test sequence:**
1. `start_survey` → `{"session_id": "test_user"}`
2. `answer_question` → `{"session_id": "test_user", "response": "John"}`  
3. `answer_question` → `{"session_id": "test_user", "response": "5 years"}`
4. `answer_question` → `{"session_id": "test_user", "response": "Developer"}`
5. `get_survey_results` → `{"session_id": "test_user"}`

### 🔧 **Validation Tool (Ready to use)**

```bash
# In Inspector:
Tool: example_validation_tool
Parameters: {
  "data": "john@email.com",
  "validation_type": "email"
}

# Returns: ✅ Valid email format
```

### 🌐 **External API Tool (Functional)**

```bash
# In Inspector:
Tool: example_external_api_tool
Parameters: {}

# Simulates real API call with structured data
```

---

## 📈 Use Cases Roadmap

### 🎯 **Already Working (Current Template)**
- ✅ Interactive Survey System
- ✅ Data Validation Tools  
- ✅ External API Integration
- ✅ Session Management Demo
- ✅ Error Handling Examples

### 🔮 **Next Expansions**
- [ ] File Manager Assistant (based on survey)
- [ ] Weather API with Smart Questions (based on API tool)
- [ ] Smart Note Organizer (based on validation)
- [ ] Code Review Assistant (expansion of analyzer)

---

## 🎓 Practical Lessons

### 💡 **From the Real Template**

| **Functionality** | **Where It Is** | **How to Expand** |
|-------------------|---------------|-------------------|
| **Session Management** | `initialize_session()` | Adapt for any use case |
| **Two-Way Flow** | Survey tools | Use question→answer→action pattern |
| **Validation** | `example_validation_tool` | Add new validation types |
| **API Integration** | `example_external_api_tool` | Connect real APIs |

### 🔧 **Functional Patterns**

```python
# Pattern 1: Session Initialization
session = initialize_session(user_id)
if "step" not in session["data"]:
    session["data"]["step"] = 1

# Pattern 2: Two-Way Question
return server.ask_user(user_id, "Question here")

# Pattern 3: Validation and Next Step  
if response.lower() in ["yes", "sim"]:
    session["data"]["step"] += 1
    
# Pattern 4: Cleanup at End
clear_session(user_id)
```

---

## 🚀 Next Steps

### 🛠️ **Want to test now?**
➡️ **Execute the template** - Functional cases are already there!

### 🔧 **Want to customize?**  
➡️ **[Complete Template](../../templates/template_fastmcp_complete.py)** - Modify existing tools

### 📚 **Want to understand better?**
➡️ **[Understanding the Server](03-understanding-existing-server.md)** - How tools work

### 🏗️ **Want to create from scratch?**
➡️ **[Developing New MCP](04-developing-new-mcp.md)** - Complete tutorial

---

## 🎯 Summary

```mermaid
graph TD
    A[Current Template] --> B[Survey System ✅]
    A --> C[Validation Tools ✅]  
    A --> D[API Integration ✅]
    A --> E[Session Management ✅]
    
    B --> F[Simple Expansions]
    C --> G[New Validators] 
    D --> H[Real APIs]
    E --> I[Complex Cases]
    
    style B fill:#e8f5e8
    style C fill:#e8f5e8
    style D fill:#e8f5e8
    style E fill:#e8f5e8
```

> 💡 **The template already has functional use cases!** Use them as a base for your own implementations.