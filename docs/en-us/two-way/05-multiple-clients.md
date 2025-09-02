# 👥 Multiple Simultaneous Clients

> **Learn to scale** your MCP servers to handle multiple clients simultaneously with intelligent session management

## 🎯 What you'll learn

✅ **Session Management** - How to isolate and manage multiple connections  
✅ **Concurrency** - Simultaneous service without conflicts  
✅ **Load Testing** - Testing with dozens of clients  
✅ **Performance** - Optimizations for high demand  

---

## 🌟 Concept: Isolated Sessions

### 🏠 **Analogy: Hotel vs House**

```mermaid
graph TD
    subgraph "🏠 Simple System (One House)"
        A1[👤 Client 1] --> H1[🏠 One House]
        A2[👤 Client 2] --> H1
        A3[👤 Client 3] --> H1
        H1 --> D1[😵 Everyone shares everything]
    end
    
    subgraph "🏨 System with Sessions (Hotel)"
        B1[👤 Client 1] --> R1[🚪 Room 101]
        B2[👤 Client 2] --> R2[🚪 Room 102] 
        B3[👤 Client 3] --> R3[🚪 Room 103]
        R1 --> D2[🛏️ Privacy]
        R2 --> D2
        R3 --> D2
    end
    
    style D1 fill:#ffebee
    style D2 fill:#e8f5e8
```

**🔴 Without Sessions:** All clients share the same data  
**🟢 With Sessions:** Each client has their own private space  

---

## 🔧 How Session Management Works

### 📋 **Data Structure**

```python
# 🎯 Example of internal structure
sessions = {
    "client_john": {
        "survey_data": {"name": "John", "age": 30},
        "last_activity": "2024-01-20T10:30:00",
        "status": "in_progress"
    },
    "client_mary": {
        "survey_data": {"name": "Mary", "age": 25},
        "last_activity": "2024-01-20T10:32:00", 
        "status": "completed"
    }
}
```

### 🔄 **Flow with Multiple Clients**

```mermaid
sequenceDiagram
    participant C1 as 👤 Client John
    participant C2 as 👤 Client Mary
    participant S as 🖥️ Server
    
    Note over C1,S: 📋 Session: "client_john"
    C1->>S: start_survey("client_john")
    S->>C1: "What's your name?"
    
    Note over C2,S: 📋 Session: "client_mary" 
    C2->>S: start_survey("client_mary")
    S->>C2: "What's your name?"
    
    C1->>S: answer_question("John")
    C2->>S: answer_question("Mary")
    
    S->>C1: "Hello John! Your age?"
    S->>C2: "Hello Mary! Your age?"
    
    Note over C1,C2: 🔄 Independent conversations!
```

---

## 🚀 Practical Test: Multiple Connections

### 🎯 **Step 1: Start the Server**

```bash
# 📁 Navigate to the server
cd ~/Projects/mcpFactory/src/servers/two_way/fastmcp

# 🚀 Run the server
uv run python server_two_way.py
```

### 🌐 **Step 2: Open Multiple Inspectors**

**Terminal 1:**
```bash
cd ~/Projects/mcpFactory
./scripts/start-inspector.sh
# ➡️ Opens browser on localhost:6274
```

**Terminal 2:**
```bash
cd ~/Projects/mcpFactory  
./scripts/start-inspector.sh --port 6275
# ➡️ Opens browser on localhost:6275
```

**Terminal 3:**
```bash
cd ~/Projects/mcpFactory
./scripts/start-inspector.sh --port 6276
# ➡️ Opens browser on localhost:6276
```

### 🎮 **Step 3: Connect All to Same Server**

**In each browser:**
- Transport: `Streamable HTTP`
- URL: `http://127.0.0.1:8080/mcp/`
- Click `Connect`

### 🏃‍♂️ **Step 4: Run Simultaneous Surveys**

```mermaid
graph TD
    subgraph "🌐 Browser 1"
        A1[start_survey session="john"]
        A2[answer_question: "John"]
        A3[answer_question: "30 years"]
    end
    
    subgraph "🌐 Browser 2"  
        B1[start_survey session="mary"]
        B2[answer_question: "Mary"]
        B3[answer_question: "25 years"]
    end
    
    subgraph "🌐 Browser 3"
        C1[start_survey session="peter"]
        C2[answer_question: "Peter"] 
        C3[answer_question: "35 years"]
    end
    
    A1 --> A2 --> A3
    B1 --> B2 --> B3
    C1 --> C2 --> C3
```

**Execute in parallel:**
1. **Browser 1**: `start_survey` with `session_id: "john"`
2. **Browser 2**: `start_survey` with `session_id: "mary"`  
3. **Browser 3**: `start_survey` with `session_id: "peter"`

### ✅ **Expected Result**

Each browser should receive personalized questions:

```
🌐 Browser 1: "Hello John! How many years of experience do you have?"
🌐 Browser 2: "Hello Mary! How many years of experience do you have?"
🌐 Browser 3: "Hello Peter! How many years of experience do you have?"
```

---

## 📊 Real-time Monitoring

### 🔍 **View All Active Sessions**

Execute in **browser 1**:
```
Tool: get_server_info
Parameters: {}
```

**Expected result:**
```json
{
  "status": "running",
  "active_sessions": ["john", "mary", "peter"],
  "total_connections": 3,
  "uptime": "5m 23s"
}
```

### 📈 **Check Specific Session**

Execute in **any browser**:
```
Tool: get_survey_results  
Parameters: session_id: "mary"
```

**Result:**
```json
{
  "session_id": "mary",
  "status": "in_progress",
  "responses": {
    "name": "Mary",
    "experience": "2-5 years"
  },
  "current_question": 3
}
```

---

## ⚡ Load Testing with Terminal Client

### 🔧 **Automated Script**

```bash
# 📁 Navigate to client
cd ~/Projects/mcpFactory/src/clients/two_way/fastmcp

# 🚀 Run multiple instances
for i in {1..5}; do
    echo "🚀 Starting client $i..."
    (uv run python client_two_way.py --session "client_$i" &)
    sleep 1
done
```

### 📊 **Performance Monitor**

```bash
# 📈 Real-time monitor (separate terminal)
watch -n 1 'echo "🔍 Active connections:"; lsof -i :8080 | wc -l'
```

---

## 🎨 Advanced Patterns

### 1. **🏷️ Session with Metadata**

```python
# ✨ Example of rich session
{
    "session_id": "user_123",
    "metadata": {
        "user_type": "premium",
        "language": "en-us", 
        "device": "mobile",
        "location": "US-CA"
    },
    "data": {...},
    "created_at": "2024-01-20T10:00:00Z",
    "last_activity": "2024-01-20T10:15:00Z"
}
```

### 2. **🔄 Session Auto-Cleanup**

```mermaid
graph TD
    A[👤 Client connects] --> B[⏰ Timer starts]
    B --> C{🕐 30min inactive?}
    C -->|No| D[💬 Continues active]
    C -->|Yes| E[🧹 Auto-cleanup]
    E --> F[💾 Save important data]
    F --> G[🗑️ Remove from memory]
    D --> C
```

### 3. **📊 Simple Load Balancing**

```python
# 🎯 Load distribution by hash
def get_server_instance(session_id):
    hash_value = hash(session_id) % 3
    servers = [
        "http://server1:8080/mcp/",
        "http://server2:8080/mcp/", 
        "http://server3:8080/mcp/"
    ]
    return servers[hash_value]
```

---

## 🚨 Common Issues and Solutions

### ❌ **Problem: Session Collision**

**Symptom:**
```
Client John: "Hello Mary! How can I help?"
```

**🔧 Solution:**
```python
# ✅ Automatic unique IDs
import uuid

session_id = f"{user_name}_{uuid.uuid4().hex[:8]}"
# Result: "john_a1b2c3d4"
```

### ❌ **Problem: Memory Leak**

**Symptom:**
```bash
# 💥 Server consumes more and more RAM
ps aux | grep python  # 2GB+ usage
```

**🔧 Solution:**
```python
# ✅ Automatic cleanup
async def cleanup_expired_sessions():
    now = datetime.utcnow()
    expired = [
        sid for sid, session in sessions.items()
        if (now - session['last_activity']).seconds > 1800  # 30min
    ]
    
    for sid in expired:
        del sessions[sid]
        print(f"🧹 Session {sid} removed (expired)")
```

### ❌ **Problem: Race Conditions**

**Symptom:**
```
# 💥 Two responses get mixed
Client A responds to Client B's question
```

**🔧 Solution:**
```python
# ✅ Lock per session
import asyncio

session_locks = {}

async def handle_request(session_id, data):
    if session_id not in session_locks:
        session_locks[session_id] = asyncio.Lock()
        
    async with session_locks[session_id]:
        # Thread-safe operation
        return await process_request(session_id, data)
```

---

## 📈 Metrics and Analytics

### 🎯 **Visual Dashboard**

Execute in terminal:
```bash
# 📊 Real-time statistics
curl http://127.0.0.1:8080/mcp/stats | jq
```

**Expected result:**
```json
{
  "active_sessions": 3,
  "total_requests": 47,
  "avg_response_time": "0.12s",
  "sessions_by_status": {
    "in_progress": 2,
    "completed": 1,
    "failed": 0
  }
}
```

### 📊 **Activity Graph**

```mermaid
xychart-beta
    title "Active Sessions Over Time"
    x-axis [10:00, 10:05, 10:10, 10:15, 10:20, 10:25, 10:30]
    y-axis "Number of Sessions" 0 --> 10
    line [1, 3, 7, 5, 8, 6, 4]
```

---

## 🎓 Practical Exercises

### 🥇 **Level 1: Basic**

**Objective:** Connect 3 simultaneous clients
- [ ] Open 3 browsers/inspectors
- [ ] Connect all to same server
- [ ] Execute surveys with different IDs  
- [ ] Verify conversations are independent

### 🥈 **Level 2: Intermediate**

**Objective:** Load test with 10 clients via terminal
- [ ] Create bash script for 10 simultaneous clients
- [ ] Monitor memory and CPU usage
- [ ] Check average response time
- [ ] Implement automatic cleanup

### 🥉 **Level 3: Advanced**

**Objective:** System with metadata and analytics
- [ ] Add rich metadata to sessions
- [ ] Create real-time stats endpoint
- [ ] Implement simple visual dashboard
- [ ] Test with 50+ simultaneous clients

---

## 🚀 Next Steps

### 🛠️ **Want to create your own MCP?**
➡️ **[Developing New MCP](04-developing-new-mcp.md)** - Complete tutorial

### 🔍 **Need to better understand the server?**
➡️ **[Understanding the Server](03-understanding-existing-server.md)** - Code analysis

### 📚 **Want to see other project examples?**
➡️ **[Main README](README.md)** - Complete index

---

## 🎯 Visual Summary

```mermaid
mindmap
  root((Multiple Clients ✅))
    Session Management
      Unique IDs
      Isolated Data
      Auto Cleanup
      Thread Safety
    Performance
      Load Testing
      Memory Monitor
      Response Time
      Concurrency  
    Patterns
      Rich Metadata
      Analytics
      Load Balancing
      Error Handling
```

> 🎉 **Congratulations!** Now you know how to scale MCP systems for hundreds of simultaneous clients!