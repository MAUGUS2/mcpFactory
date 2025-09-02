# 🛠️ Developing Your New MCP Server

> **Complete step-by-step tutorial** to create your own two-way MCP server from scratch

## 🎯 What you'll build

By the end of this tutorial, you'll have:
- ✅ **Custom MCP server** with two-way communication
- ✅ **Session management** for multiple users
- ✅ **Your own use case** implemented
- ✅ **Production-ready patterns** applied

**Time needed:** 30-45 minutes

---

## 🏁 Starting Point: Template vs Scratch

### 🚀 **Option 1: Use Template (Recommended)**

```bash
# Copy the complete template
cp /path/to/mcpFactory/templates/template_fastmcp_complete.py my_server.py

# Customize for your use case
# Template includes: tools, resources, prompts, sampling, session management
```

### 🔧 **Option 2: Build from Scratch**

We'll walk through building from zero to understand every component.

**Let's start with Option 2 for learning!**

---

## 📋 Step 1: Project Setup (5 minutes)

### 🏗️ **Create Project Structure**

```bash
# Create your project directory
mkdir my_smart_assistant
cd my_smart_assistant

# Create the basic structure
mkdir -p {src,tests,docs}
touch src/server.py
touch requirements.txt
touch README.md
```

### 📦 **Install Dependencies**

**requirements.txt:**
```txt
fastmcp>=0.3.0
pydantic>=2.0.0
uvicorn>=0.20.0
```

**Install:**
```bash
# Install with uv (recommended)
uv add fastmcp pydantic uvicorn

# Or with pip
pip install -r requirements.txt
```

---

## 🧠 Step 2: Core Server Setup (10 minutes)

### 🏗️ **Basic Server Structure**

**src/server.py:**
```python
#!/usr/bin/env python3
"""
Smart Assistant MCP Server with Two-Way Communication
A practical example of intelligent bidirectional interaction.
"""

import asyncio
import json
from datetime import datetime
from typing import Dict, Any, Optional, List
from fastmcp import FastMCP

# Server Configuration
SERVER_NAME = "Smart Assistant MCP Server"  
SERVER_DESCRIPTION = "Intelligent assistant with two-way communication"
SERVER_PORT = 8080

# Initialize FastMCP
app = FastMCP(SERVER_NAME, description=SERVER_DESCRIPTION)

# Global session storage
sessions: Dict[str, Dict[str, Any]] = {}

def initialize_session(user_id: str) -> Dict[str, Any]:
    """Initialize or get existing session for a user"""
    if user_id not in sessions:
        sessions[user_id] = {
            "data": {},
            "created_at": datetime.utcnow().isoformat(),
            "last_activity": datetime.utcnow().isoformat()
        }
    else:
        # Update activity timestamp
        sessions[user_id]["last_activity"] = datetime.utcnow().isoformat()
    
    return sessions[user_id]

def clear_session(user_id: str) -> None:
    """Clear session data for a user"""
    if user_id in sessions:
        del sessions[user_id]

if __name__ == "__main__":
    # Run the server
    app.run(host="127.0.0.1", port=SERVER_PORT)
```

### ✅ **Test Basic Setup**

```bash
# Run your server
cd my_smart_assistant
uv run python src/server.py

# Should see:
# 🚀 Starting FastMCP Smart Assistant Server...
# 📡 Server running on: http://127.0.0.1:8080/mcp/
```

---

## 🛠️ Step 3: Your First Two-Way Tool (10 minutes)

Let's create a **Code Review Assistant** that asks intelligent questions:

### 🔍 **Code Review Tool**

Add this to your `server.py`:

```python
@app.tool()
async def start_code_review(user_id: str, code_snippet: str = None) -> str:
    """
    Start an intelligent code review session
    
    Args:
        user_id: Unique identifier for the user session
        code_snippet: Code to review (optional, can be provided later)
    
    Returns:
        str: Response or question for the user
    """
    session = initialize_session(user_id)
    
    # If no code provided, ask for it
    if not code_snippet:
        return app.ask_user(
            user_id,
            "🔍 **Code Review Assistant**\n\n" +
            "I'll help you review your code with intelligent questions.\n\n" +
            "📝 Please paste your code snippet below:"
        )
    
    # Analyze the code (simplified analysis)
    analysis = analyze_code(code_snippet)
    session["data"]["code"] = code_snippet
    session["data"]["analysis"] = analysis
    
    # Ask what type of review they want
    return app.ask_user(
        user_id,
        f"🧠 **Code Analysis Complete**\n\n" +
        f"📊 **Code Stats:**\n" +
        f"• Lines: {analysis['lines']}\n" +
        f"• Functions: {analysis['functions']}\n" +
        f"• Complexity: {analysis['complexity']}\n\n" +
        f"❓ **What type of review do you need?**\n" +
        f"1️⃣ Security vulnerabilities\n" +
        f"2️⃣ Performance optimization\n" +
        f"3️⃣ Code quality & style\n" +
        f"4️⃣ Architecture suggestions\n" +
        f"5️⃣ Comprehensive review"
    )

@app.tool()
async def provide_code_review_input(user_id: str, input_data: str) -> str:
    """
    Handle user input for code review process
    
    Args:
        user_id: User session identifier
        input_data: User's input (code or review choice)
    
    Returns:
        str: Next question or review results
    """
    session = initialize_session(user_id)
    
    # Check if this is code input
    if "data" not in session["data"] or "code" not in session["data"]:
        # This is the code snippet
        return await start_code_review(user_id, input_data)
    
    # This is the review type choice
    review_type = input_data.strip()
    code = session["data"]["code"]
    analysis = session["data"]["analysis"]
    
    if review_type in ["1", "security", "Security vulnerabilities"]:
        return perform_security_review(code, analysis)
    elif review_type in ["2", "performance", "Performance optimization"]:
        return perform_performance_review(code, analysis)
    elif review_type in ["3", "quality", "Code quality & style"]:
        return perform_quality_review(code, analysis)
    elif review_type in ["4", "architecture", "Architecture suggestions"]:
        return perform_architecture_review(code, analysis)
    elif review_type in ["5", "comprehensive", "Comprehensive review"]:
        return perform_comprehensive_review(code, analysis)
    else:
        return app.ask_user(
            user_id,
            "❌ **Invalid choice**\n\n" +
            "Please choose a number (1-5) or type the full option name."
        )

def analyze_code(code: str) -> Dict[str, Any]:
    """Analyze code and return basic metrics"""
    lines = len(code.split('\n'))
    functions = code.count('def ') + code.count('function ')
    
    # Simple complexity estimation
    complexity = "Low"
    if lines > 100:
        complexity = "High"
    elif lines > 50:
        complexity = "Medium"
    
    return {
        "lines": lines,
        "functions": functions,
        "complexity": complexity,
        "language": detect_language(code)
    }

def detect_language(code: str) -> str:
    """Detect programming language"""
    if 'def ' in code and 'import ' in code:
        return "Python"
    elif 'function ' in code and 'const ' in code:
        return "JavaScript"
    elif '#include' in code:
        return "C/C++"
    else:
        return "Unknown"

def perform_security_review(code: str, analysis: Dict) -> str:
    """Perform security-focused code review"""
    issues = []
    
    # Simple security checks
    if 'eval(' in code:
        issues.append("🚨 **Critical**: Using eval() - potential code injection risk")
    
    if 'password' in code.lower() and '=' in code:
        issues.append("⚠️ **High**: Hardcoded password detected")
    
    if 'subprocess' in code and 'shell=True' in code:
        issues.append("🔶 **Medium**: subprocess with shell=True - command injection risk")
    
    if not issues:
        issues.append("✅ **Good**: No obvious security vulnerabilities found")
    
    result = "🔐 **Security Review Results**\n\n"
    for issue in issues:
        result += f"• {issue}\n"
    
    result += "\n💡 **Recommendations:**\n"
    result += "• Use input validation for all user data\n"
    result += "• Store secrets in environment variables\n" 
    result += "• Consider using parameterized queries\n"
    result += "• Implement proper authentication checks"
    
    return result

def perform_performance_review(code: str, analysis: Dict) -> str:
    """Perform performance-focused code review"""
    suggestions = []
    
    # Simple performance checks
    if 'for ' in code and 'append(' in code:
        suggestions.append("🔄 Consider list comprehension instead of append() in loops")
    
    if code.count('for ') > 3:
        suggestions.append("🎯 Multiple loops detected - consider vectorization or caching")
    
    if 'time.sleep(' in code:
        suggestions.append("⏰ Consider async operations instead of sleep()")
    
    result = "⚡ **Performance Review Results**\n\n"
    if suggestions:
        for suggestion in suggestions:
            result += f"• {suggestion}\n"
    else:
        result += "✅ **Good**: Code looks optimized for current complexity\n"
    
    result += "\n🚀 **General Performance Tips:**\n"
    result += "• Profile before optimizing\n"
    result += "• Cache expensive computations\n"
    result += "• Use appropriate data structures\n"
    result += "• Consider memory usage patterns"
    
    return result

def perform_quality_review(code: str, analysis: Dict) -> str:
    """Perform code quality review"""
    issues = []
    
    # Simple quality checks
    if len([line for line in code.split('\n') if len(line) > 100]) > 0:
        issues.append("📏 Some lines are longer than 100 characters")
    
    if code.count('#') < analysis['lines'] / 10:
        issues.append("📝 Consider adding more comments for clarity")
    
    if 'TODO' in code or 'FIXME' in code:
        issues.append("🚧 TODO/FIXME comments found - consider addressing")
    
    result = "💎 **Code Quality Review Results**\n\n"
    if issues:
        for issue in issues:
            result += f"• {issue}\n"
    else:
        result += "✅ **Excellent**: Code follows good quality practices\n"
    
    result += "\n🎯 **Best Practices:**\n"
    result += "• Follow consistent naming conventions\n"
    result += "• Write descriptive function names\n"
    result += "• Keep functions focused and small\n"
    result += "• Use type hints where applicable"
    
    return result

def perform_architecture_review(code: str, analysis: Dict) -> str:
    """Perform architecture review"""
    return "🏗️ **Architecture Review Results**\n\n" + \
           f"📊 **Current Structure:**\n" + \
           f"• Complexity: {analysis['complexity']}\n" + \
           f"• Functions: {analysis['functions']}\n\n" + \
           "💡 **Architectural Suggestions:**\n" + \
           "• Consider separating concerns into modules\n" + \
           "• Implement error handling patterns\n" + \
           "• Use dependency injection for testability\n" + \
           "• Consider design patterns if complexity grows"

def perform_comprehensive_review(code: str, analysis: Dict) -> str:
    """Perform comprehensive review"""
    security = perform_security_review(code, analysis)
    performance = perform_performance_review(code, analysis)
    quality = perform_quality_review(code, analysis)
    
    return "📋 **Comprehensive Code Review**\n\n" + \
           security + "\n\n" + \
           "---\n\n" + \
           performance + "\n\n" + \
           "---\n\n" + \
           quality
```

---

## 🧪 Step 4: Test Your Code Review Assistant (5 minutes)

### 🚀 **Start Your Server**

```bash
uv run python src/server.py
```

### 🌐 **Connect with Inspector**

```bash
# In another terminal
./scripts/start-inspector.sh
# Connect to: http://127.0.0.1:8080/mcp/
```

### 🎮 **Test the Flow**

1. **Tool**: `start_code_review`
   **Parameters**: `{"user_id": "test_developer"}`

2. **Expected**: Server asks for code snippet

3. **Tool**: `provide_code_review_input`
   **Parameters**: 
   ```json
   {
     "user_id": "test_developer",
     "input_data": "def process_user_data(data):\n    eval(data)\n    password = 'secret123'\n    return True"
   }
   ```

4. **Expected**: Server analyzes and asks what type of review

5. **Tool**: `provide_code_review_input`
   **Parameters**: 
   ```json
   {
     "user_id": "test_developer", 
     "input_data": "1"
   }
   ```

6. **Expected**: Security review with vulnerabilities found!

---

## 🔧 Step 5: Add Support Tools (5 minutes)

Add these utility tools to make your server more useful:

```python
@app.tool()
async def get_session_info(user_id: str) -> str:
    """Get current session information"""
    if user_id not in sessions:
        return json.dumps({
            "status": "no_session", 
            "message": "No active session found"
        }, indent=2)
    
    session = sessions[user_id]
    return json.dumps({
        "status": "active",
        "created_at": session["created_at"],
        "last_activity": session["last_activity"],
        "has_code": "code" in session["data"],
        "analysis_complete": "analysis" in session["data"]
    }, indent=2)

@app.tool() 
async def clear_user_session(user_id: str) -> str:
    """Clear user session and start fresh"""
    clear_session(user_id)
    return f"✅ Session cleared for user: {user_id}\nReady for new code review!"

@app.tool()
async def get_server_stats() -> str:
    """Get server statistics"""
    return json.dumps({
        "active_sessions": len(sessions),
        "session_ids": list(sessions.keys()),
        "server_name": SERVER_NAME,
        "version": "1.0.0"
    }, indent=2)
```

---

## 🚀 Step 6: Production Enhancements (Optional)

### 🛡️ **Add Error Handling**

```python
import logging
from typing import Union

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.tool()
async def start_code_review(user_id: str, code_snippet: str = None) -> str:
    """Enhanced version with error handling"""
    try:
        if not user_id:
            raise ValueError("user_id is required")
        
        session = initialize_session(user_id)
        
        if not code_snippet:
            logger.info(f"Code review started for user: {user_id}")
            return app.ask_user(
                user_id,
                "🔍 **Code Review Assistant**\n\n" +
                "I'll help you review your code with intelligent questions.\n\n" +
                "📝 Please paste your code snippet below:"
            )
        
        # Validate code input
        if len(code_snippet.strip()) < 10:
            return app.ask_user(
                user_id,
                "⚠️ **Code too short**\n\n" +
                "Please provide a more substantial code snippet (at least 10 characters)."
            )
        
        analysis = analyze_code(code_snippet)
        session["data"]["code"] = code_snippet
        session["data"]["analysis"] = analysis
        
        logger.info(f"Code analyzed for user {user_id}: {analysis['lines']} lines")
        
        return app.ask_user(
            user_id,
            f"🧠 **Code Analysis Complete**\n\n" +
            f"📊 **Code Stats:**\n" +
            f"• Lines: {analysis['lines']}\n" +
            f"• Functions: {analysis['functions']}\n" +
            f"• Complexity: {analysis['complexity']}\n" +
            f"• Language: {analysis['language']}\n\n" +
            f"❓ **What type of review do you need?**\n" +
            f"1️⃣ Security vulnerabilities\n" +
            f"2️⃣ Performance optimization\n" +
            f"3️⃣ Code quality & style\n" +
            f"4️⃣ Architecture suggestions\n" +
            f"5️⃣ Comprehensive review"
        )
    
    except Exception as e:
        logger.error(f"Error in start_code_review: {e}")
        return f"❌ **Error**: {str(e)}\n\nPlease try again or contact support."
```

### 🧹 **Add Session Cleanup**

```python
import threading
import time

def cleanup_old_sessions():
    """Remove sessions older than 1 hour"""
    while True:
        try:
            now = datetime.utcnow()
            to_remove = []
            
            for session_id, session in sessions.items():
                last_activity = datetime.fromisoformat(session["last_activity"])
                if (now - last_activity).total_seconds() > 3600:  # 1 hour
                    to_remove.append(session_id)
            
            for session_id in to_remove:
                del sessions[session_id]
                logger.info(f"Cleaned up expired session: {session_id}")
            
            time.sleep(300)  # Check every 5 minutes
            
        except Exception as e:
            logger.error(f"Error in cleanup: {e}")
            time.sleep(300)

# Start cleanup thread
cleanup_thread = threading.Thread(target=cleanup_old_sessions, daemon=True)
cleanup_thread.start()
```

---

## ✅ Step 7: Final Testing & Deployment

### 🧪 **Complete Test Scenario**

Test your server with this complete flow:

```bash
# 1. Security review
start_code_review(user_id="dev1") 
→ provide code with security issues
→ choose security review
→ get detailed security analysis

# 2. Performance review  
clear_user_session(user_id="dev1")
start_code_review(user_id="dev1")
→ provide performance-heavy code
→ choose performance review
→ get optimization suggestions

# 3. Multiple users
start_code_review(user_id="dev2")
get_server_stats() → should show 2 active sessions
```

### 📦 **Package Your Server**

Create a production-ready package:

**README.md:**
```markdown
# Smart Code Review Assistant

Intelligent MCP server with two-way communication for code review.

## Quick Start

1. Install: `uv install`
2. Run: `uv run python src/server.py`
3. Connect: `http://127.0.0.1:8080/mcp/`

## Features

- Interactive code review
- Multiple review types
- Session management
- Multiple concurrent users
```

**pyproject.toml** (for uv):
```toml
[project]
name = "smart-code-review-mcp"
version = "1.0.0"
description = "Intelligent MCP server for code review"
dependencies = [
    "fastmcp>=0.3.0",
    "pydantic>=2.0.0",
    "uvicorn>=0.20.0"
]
```

---

## 🎉 Congratulations!

You've built a complete **two-way MCP server** with:

### ✅ **What You Accomplished**
- 🧠 **Intelligent conversation flow** - Server asks contextual questions
- 🔄 **Two-way communication** - Bidirectional interaction patterns
- 👥 **Session management** - Multiple users simultaneously  
- 🛠️ **Practical use case** - Code review assistant
- 🏗️ **Production patterns** - Error handling, logging, cleanup

### 🎯 **Key Patterns You Learned**
- **Initialize → Ask → Process → Respond** - Core two-way flow
- **Session isolation** - User data separation
- **Context building** - Using previous answers in new questions
- **Error handling** - Graceful failure recovery

---

## 🚀 What's Next?

### 🔧 **Extend Your Server**
- Add more review types
- Integrate with external APIs
- Add file upload capability
- Implement review history

### 👥 **Scale It**
➡️ **[Multiple Clients](05-multiple-clients.md)** - Handle more concurrent users

### 💡 **Get Inspired**
➡️ **[Practical Use Cases](06-practical-use-cases.md)** - More examples and patterns

### 🎓 **Advanced Topics**
- Persistent storage (database integration)
- Authentication and authorization  
- Rate limiting and monitoring
- CI/CD deployment

---

## 🎯 Summary

```mermaid
graph TD
    A[📋 Setup Project] --> B[🧠 Core Server]
    B --> C[🛠️ Two-Way Tool]
    C --> D[🧪 Test Flow]
    D --> E[🔧 Support Tools]
    E --> F[🚀 Production Ready]
    
    style F fill:#e8f5e8
```

> 🎉 **You've mastered two-way MCP development!** Your server can now hold intelligent conversations and provide personalized assistance.

**Template reminder**: For future projects, use the complete template at `templates/template_fastmcp_complete.py` to start faster!