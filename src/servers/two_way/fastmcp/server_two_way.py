#!/usr/bin/env python3
"""
🔄 TWO-WAY COMMUNICATION SERVER  
🎯 Goal: Demonstrate bidirectional communication with StreamableHTTP
📡 Transport: StreamableHTTP (bidirectional communication)
⚡ Framework: FastMCP

🔍 DEMONSTRATED FUNCTIONALITIES:
- Tools that ask questions back to the client
- Interactive questionnaire with step-by-step questions
- Client-server dialogue simulation
- Bidirectional data flow
- Session state management
- Context-aware responses

🎨 DIDACTIC COMPARISON:
- Traditional MCP: Client calls tool → tool responds (unidirectional)
- Two-Way MCP: Client calls tool → tool asks questions → client responds → tool continues (bidirectional)

🌐 STREAMABLE HTTP ADVANTAGES:
- Persistent connection for back-and-forth communication
- Real-time interaction capability
- Stateful conversation management
- Interactive user experience
"""

import asyncio
import logging
from datetime import datetime
from fastmcp import FastMCP, Context
from typing import Dict, List, Optional, Any

# 🔇 Configure less verbose logs
logging.getLogger("uvicorn").setLevel(logging.WARNING)
logging.getLogger("websockets").setLevel(logging.WARNING)

# ═══════════════════════════════════════════════════════════════════════════════
#                            FASTMCP STREAMABLE HTTP CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════

# 🌐 FastMCP with StreamableHTTP for bidirectional communication
mcp = FastMCP("FastMCP Two-Way Interactive Survey Server")

# 📊 Survey data and session management
survey_sessions: Dict[str, Dict[str, Any]] = {}
survey_questions = [
    {
        "id": 1,
        "question": "What's your favorite programming language?",
        "options": ["Python", "JavaScript", "Java", "Go", "Rust", "Other"],
        "type": "single_choice"
    },
    {
        "id": 2, 
        "question": "How many years of programming experience do you have?",
        "options": ["0-1 years", "2-5 years", "5-10 years", "10+ years"],
        "type": "single_choice"
    },
    {
        "id": 3,
        "question": "What type of projects do you work on most?",
        "options": ["Web Development", "Mobile Apps", "Data Science", "AI/ML", "DevOps", "Games"],
        "type": "single_choice"
    },
    {
        "id": 4,
        "question": "Rate your interest in MCP (Model Context Protocol) from 1-5",
        "options": ["1 - Not interested", "2 - Slightly interested", "3 - Moderately interested", "4 - Very interested", "5 - Extremely interested"],
        "type": "single_choice"
    }
]

server_start_time = datetime.now()

# ═══════════════════════════════════════════════════════════════════════════════
#                       TWO-WAY COMMUNICATION TOOLS
# ═══════════════════════════════════════════════════════════════════════════════

@mcp.tool
async def start_survey(session_id: str = "default", ctx: Context = None) -> str:
    """
    🔄 Start an interactive survey with bidirectional communication.
    
    This tool demonstrates how a server can initiate a conversation
    with the client by asking questions and waiting for responses.
    
    Args:
        session_id: Unique identifier for this survey session
        ctx: Context object for bidirectional communication
    """
    global survey_sessions
    
    # 🎨 Visual logging
    print("=" * 70)
    print(f"🔄 [TWO_WAY] STARTING INTERACTIVE SURVEY")
    print("=" * 70)
    print(f"📝 [TWO_WAY] Session: {session_id}")
    print(f"🌐 [TWO_WAY] Transport: StreamableHTTP (Bidirectional)")
    print(f"⏰ [TWO_WAY] Started at: {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 70)
    
    if ctx:
        await ctx.info("---")
        await ctx.info(f"🔄 [TWO_WAY] Starting interactive survey session: {session_id}")
        await ctx.info("🌐 [TWO_WAY] Using StreamableHTTP for bidirectional communication")
    
    # Initialize session
    survey_sessions[session_id] = {
        "current_question": 0,
        "answers": [],
        "started_at": datetime.now(),
        "status": "active"
    }
    
    # Get first question
    current_q = survey_questions[0]
    session = survey_sessions[session_id]
    session["current_question"] = 1
    
    # Format question with options
    options_text = "\n".join([f"   {i+1}. {option}" for i, option in enumerate(current_q["options"])])
    
    response = f"""🔄 INTERACTIVE SURVEY STARTED - Session: {session_id}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 Welcome to the Two-Way Communication Demo!
📝 This survey demonstrates bidirectional communication using StreamableHTTP.

❓ Question {current_q['id']}/{len(survey_questions)}: {current_q['question']}

📋 Options:
{options_text}

🔄 To answer, use the tool: answer_question
   Example: answer_question(session_id="{session_id}", answer="1")

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
    
    if ctx:
        await ctx.info(f"📋 [TWO_WAY] Presented question {current_q['id']}")
        await ctx.info("---")
    
    print(f"📤 [TWO_WAY] Survey started for session: {session_id}")
    print(f"❓ [TWO_WAY] Waiting for answer to question: {current_q['id']}")
    print("=" * 70)
    print()
    
    return response

@mcp.tool 
async def answer_question(session_id: str, answer: str, ctx: Context = None) -> str:
    """
    🔄 Answer the current survey question and get the next one.
    
    This tool demonstrates the bidirectional flow: client answers → 
    server processes → server asks next question → repeat.
    
    Args:
        session_id: Session identifier
        answer: Answer to the current question (option number or text)
        ctx: Context object for logging
    """
    global survey_sessions
    
    # 🎨 Visual logging
    print("=" * 70)
    print(f"🔄 [TWO_WAY] PROCESSING ANSWER")
    print("=" * 70)
    print(f"📝 [TWO_WAY] Session: {session_id}")
    print(f"💬 [TWO_WAY] Answer received: '{answer}'")
    print("-" * 70)
    
    if ctx:
        await ctx.info("---")
        await ctx.info(f"🔄 [TWO_WAY] Processing answer for session: {session_id}")
        await ctx.info(f"💬 [TWO_WAY] Answer: '{answer}'")
    
    # Validate session
    if session_id not in survey_sessions:
        error_msg = f"❌ Session '{session_id}' not found. Start survey first with: start_survey(session_id='{session_id}')"
        if ctx:
            await ctx.error(f"Session {session_id} not found")
        return error_msg
    
    session = survey_sessions[session_id]
    
    if session["status"] != "active":
        return f"❌ Survey session '{session_id}' is no longer active."
    
    current_question_index = session["current_question"] - 1
    
    if current_question_index >= len(survey_questions):
        return f"❌ No more questions available for session '{session_id}'."
    
    # Process current answer
    current_q = survey_questions[current_question_index]
    
    # Validate answer
    try:
        answer_num = int(answer)
        if 1 <= answer_num <= len(current_q["options"]):
            selected_option = current_q["options"][answer_num - 1]
            session["answers"].append({
                "question_id": current_q["id"],
                "question": current_q["question"],
                "answer_number": answer_num,
                "answer_text": selected_option,
                "answered_at": datetime.now()
            })
        else:
            return f"❌ Invalid option. Please choose a number between 1 and {len(current_q['options'])}"
    except ValueError:
        # Allow text answers too
        session["answers"].append({
            "question_id": current_q["id"], 
            "question": current_q["question"],
            "answer_number": None,
            "answer_text": answer,
            "answered_at": datetime.now()
        })
        selected_option = answer
    
    print(f"✅ [TWO_WAY] Answer recorded: '{selected_option}'")
    
    # Check if there are more questions
    session["current_question"] += 1
    next_question_index = session["current_question"] - 1
    
    if next_question_index >= len(survey_questions):
        # Survey completed
        session["status"] = "completed"
        session["completed_at"] = datetime.now()
        
        if ctx:
            await ctx.info(f"🎉 [TWO_WAY] Survey completed for session: {session_id}")
            await ctx.info("---")
        
        print(f"🎉 [TWO_WAY] Survey completed for session: {session_id}")
        print("=" * 70)
        print()
        
        return f"""🎉 SURVEY COMPLETED - Session: {session_id}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Thank you for completing the interactive survey!
🔄 This demonstrated bidirectional communication using StreamableHTTP.

📊 Use the tool 'get_survey_results' to see your complete responses.
   Example: get_survey_results(session_id="{session_id}")

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
    
    # Get next question
    next_q = survey_questions[next_question_index]
    options_text = "\n".join([f"   {i+1}. {option}" for i, option in enumerate(next_q["options"])])
    
    response = f"""✅ Answer recorded: "{selected_option}"

❓ Question {next_q['id']}/{len(survey_questions)}: {next_q['question']}

📋 Options:
{options_text}

🔄 To answer, use: answer_question(session_id="{session_id}", answer="X")"""
    
    if ctx:
        await ctx.info(f"📋 [TWO_WAY] Presented next question {next_q['id']}")
        await ctx.info("---")
    
    print(f"❓ [TWO_WAY] Next question presented: {next_q['id']}")
    print("=" * 70)
    print()
    
    return response

@mcp.tool
async def get_survey_results(session_id: str, ctx: Context = None) -> str:
    """
    📊 Get complete survey results for a session.
    
    Args:
        session_id: Session identifier
        ctx: Context object for logging
    """
    if ctx:
        await ctx.info(f"📊 [TWO_WAY] Retrieving results for session: {session_id}")
    
    if session_id not in survey_sessions:
        return f"❌ Session '{session_id}' not found."
    
    session = survey_sessions[session_id]
    
    if not session["answers"]:
        return f"📭 No answers recorded for session '{session_id}' yet."
    
    # Format results
    results_lines = [f"📊 SURVEY RESULTS - Session: {session_id}"]
    results_lines.append("━" * 70)
    results_lines.append("")
    results_lines.append(f"📅 Started: {session['started_at'].strftime('%H:%M:%S')}")
    if session["status"] == "completed":
        results_lines.append(f"✅ Completed: {session['completed_at'].strftime('%H:%M:%S')}")
        duration = session['completed_at'] - session['started_at']
        results_lines.append(f"⏱️ Duration: {duration.total_seconds():.1f} seconds")
    else:
        results_lines.append(f"🔄 Status: In progress ({len(session['answers'])}/{len(survey_questions)} questions)")
    
    results_lines.append("")
    results_lines.append("📝 Answers:")
    
    for i, answer in enumerate(session["answers"], 1):
        results_lines.append(f"   {i}. {answer['question']}")
        results_lines.append(f"      ✅ {answer['answer_text']}")
        results_lines.append("")
    
    results_lines.append("━" * 70)
    results_lines.append("🔄 This survey demonstrated StreamableHTTP bidirectional communication!")
    
    return "\n".join(results_lines)

@mcp.tool
async def list_active_sessions(ctx: Context = None) -> str:
    """
    📋 List all active survey sessions.
    
    Args:
        ctx: Context object for logging
    """
    if ctx:
        await ctx.info("📋 [TWO_WAY] Listing all survey sessions")
    
    if not survey_sessions:
        return "📭 No survey sessions found."
    
    sessions_lines = ["📋 ACTIVE SURVEY SESSIONS"]
    sessions_lines.append("━" * 50)
    sessions_lines.append("")
    
    for session_id, session in survey_sessions.items():
        status_emoji = "✅" if session["status"] == "completed" else "🔄"
        progress = f"{len(session['answers'])}/{len(survey_questions)}"
        sessions_lines.append(f"{status_emoji} {session_id}")
        sessions_lines.append(f"   📊 Progress: {progress} questions")
        sessions_lines.append(f"   📅 Started: {session['started_at'].strftime('%H:%M:%S')}")
        sessions_lines.append(f"   🎯 Status: {session['status']}")
        sessions_lines.append("")
    
    sessions_lines.append("━" * 50)
    
    return "\n".join(sessions_lines)

@mcp.tool
async def get_server_info(ctx: Context = None) -> str:
    """
    📊 Get information about the Two-Way Communication server.
    
    Args:
        ctx: Context object for logging
    """
    if ctx:
        await ctx.debug("📊 [TWO_WAY] Gathering server information...")
    
    uptime = datetime.now() - server_start_time
    
    info = f"""🔄 TWO-WAY COMMUNICATION SERVER INFO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 Purpose: Demonstrate bidirectional communication with StreamableHTTP
📡 Transport: StreamableHTTP (enables real-time bidirectional communication)
🌐 Server: FastMCP built-in HTTP server
🔗 Port: 8080 (default)
🎨 Framework: FastMCP 2.x

🔄 Bidirectional Communication Features:
✅ Tools can ask questions back to clients
✅ Interactive step-by-step workflows
✅ Session state management
✅ Real-time client-server dialogue
✅ Context-aware responses
✅ Persistent conversation tracking

📊 Current Session Statistics:
- Total sessions: {len(survey_sessions)}
- Active sessions: {len([s for s in survey_sessions.values() if s['status'] == 'active'])}
- Completed sessions: {len([s for s in survey_sessions.values() if s['status'] == 'completed'])}
- Survey questions available: {len(survey_questions)}

🌐 StreamableHTTP Advantages for Two-Way Communication:
✅ Persistent connections for back-and-forth dialogue
✅ Real-time interactive experiences
✅ Stateful conversation management
✅ Better user engagement
✅ Event-driven communication patterns

🚀 Server Status:
- Uptime: {uptime}
- Started: {server_start_time.strftime('%H:%M:%S')}
- Status: Running (Two-Way Communication Ready)
- Server URL: http://127.0.0.1:8080

🎯 Demo Tools Available:
- start_survey: Begin interactive questionnaire
- answer_question: Respond to survey questions
- get_survey_results: View complete results
- list_active_sessions: See all sessions
- get_server_info: This information

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
    
    return info

# ═══════════════════════════════════════════════════════════════════════════════
#                               SERVER MAIN
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import time
    import threading
    
    def print_startup_info():
        time.sleep(0.5)  # Wait for FastMCP to finish internal logs
        print("\n" + "=" * 70)
        print("🔄 [TWO_WAY] FastMCP Two-Way Communication Server")
        print("🎯 [TWO_WAY] Demonstrates bidirectional communication with StreamableHTTP")
        print("🚀 [TWO_WAY] Server ready for interactive sessions")
        print("🌐 [TWO_WAY] Available at: http://127.0.0.1:8080")
        print("📋 [TWO_WAY] Try: start_survey(session_id='test')")
        print("🛑 [TWO_WAY] Press Ctrl+C to stop")
        print("=" * 70)
    
    # Run custom logs in separate thread
    threading.Thread(target=print_startup_info, daemon=True).start()
    
    # Use StreamableHTTP transport for bidirectional communication
    mcp.run(transport="streamable-http", port=8080)

# 📊 BIDIRECTIONAL COMMUNICATION FEATURES DEMONSTRATED:
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ✅ Tools that ask questions back to the client
# ✅ Interactive step-by-step workflows
# ✅ Session state management between tool calls  
# ✅ Real-time client-server dialogue
# ✅ Context-aware response generation
# ✅ StreamableHTTP persistent connections
# ✅ Event-driven communication patterns