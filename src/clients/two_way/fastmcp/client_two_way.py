#!/usr/bin/env python3
"""
🔄 TWO-WAY COMMUNICATION CLIENT
🎯 Goal: Demonstrate client-side of bidirectional communication
📡 Transport: StreamableHTTP (bidirectional communication)
⚡ Framework: FastMCP Client

🔍 DEMONSTRATED FUNCTIONALITIES:
- Participating in interactive dialogues with server
- Responding to server-initiated questions
- Managing bidirectional conversation flow
- Real-time interactive user experience
- Session-based communication

🎨 USER EXPERIENCE:
- Server asks questions one by one
- Client responds interactively
- Conversation flows naturally
- Real-time feedback and progression
"""

import asyncio
import logging
from fastmcp import Client

# Configure logging to be less verbose for clean UI
logging.basicConfig(
    level=logging.WARNING,  # Only show warnings and errors
    format='%(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Disable HTTP request logs for clean interface
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("mcp.client.streamable_http").setLevel(logging.WARNING)

def extract_clean_text(result):
    """Extract clean text from MCP result for better UI presentation."""
    if hasattr(result, 'data'):
        return result.data
    elif hasattr(result, 'content') and result.content:
        return result.content[0].text
    else:
        return str(result)

def print_clean_header(title, char="=", width=60):
    """Print a clean header for better visual organization."""
    print(f"\n{char * width}")
    print(f"{title.center(width)}")
    print(f"{char * width}")

async def two_way_demo():
    """
    🔄 Demonstrate interactive bidirectional communication with clean UI.
    
    This function shows how a client can participate in a 
    back-and-forth conversation with the server.
    """
    print_clean_header("🔄 TWO-WAY COMMUNICATION DEMO", "=", 70)
    print("📡 Connecting to StreamableHTTP server...")
    print("🌐 Server: http://127.0.0.1:8080/mcp/")
    print("❗️ Make sure the two-way server is running!")

    client = Client("http://127.0.0.1:8080/mcp/")

    try:
        async with client:
            print("✅ Connected to Two-Way Communication Server!")
            
            # Show available tools
            print_clean_header("📋 AVAILABLE TOOLS", "-", 50)
            
            tools = await client.list_tools()
            print(f"🛠️  Found {len(tools)} bidirectional tools:")
            for i, tool in enumerate(tools, 1):
                print(f"   {i}. {tool.name}")
            
            # Get server info 
            print_clean_header("📊 SERVER STATUS", "-", 50)
            server_info_result = await client.call_tool("get_server_info")
            server_info = extract_clean_text(server_info_result)
            print(server_info)
            
            # Start interactive survey
            print_clean_header("🔄 STARTING INTERACTIVE SURVEY", "-", 50)
            
            session_id = "demo_session"
            
            # Step 1: Start the survey (server will ask first question)
            print(f"🎯 Starting interactive survey with session_id: {session_id}")
            survey_start_result = await client.call_tool("start_survey", {"session_id": session_id})
            survey_start = extract_clean_text(survey_start_result)
            print(survey_start)
            
            # Step 2: Answer questions interactively
            logger.info("—" * 60)
            logger.info("🔄 INTERACTIVE QUESTION-ANSWER FLOW")
            logger.info("—" * 60)
            
            # Simulate interactive answers (in real usage, these would come from user input)
            demo_answers = [
                ("3", "Java"),        # Question 1: Favorite programming language
                ("2", "2-5 years"),   # Question 2: Years of experience  
                ("1", "Web Development"), # Question 3: Type of projects
                ("4", "Very interested")  # Question 4: Interest in MCP
            ]
            
            for i, (answer_num, answer_desc) in enumerate(demo_answers, 1):
                logger.info(f"🤖 Demo Answer {i}: Selecting option {answer_num} ({answer_desc})")
                
                # Send answer and get next question (or completion)
                response = await client.call_tool("answer_question", {"session_id": session_id, "answer": answer_num})
                print(response)
                print()  # Add spacing between questions
                
                # Small delay to simulate user thinking time
                await asyncio.sleep(1)
            
            # Step 3: Get final results
            logger.info("—" * 60)
            logger.info("📊 GETTING COMPLETE SURVEY RESULTS")
            logger.info("—" * 60)
            
            results = await client.call_tool("get_survey_results", {"session_id": session_id})
            print(results)
            
            # Step 4: List all sessions
            logger.info("—" * 60)
            logger.info("📋 LISTING ALL SURVEY SESSIONS")
            logger.info("—" * 60)
            
            sessions = await client.call_tool("list_active_sessions")
            print(sessions)

    except Exception as e:
        logger.error(f"❌ Error during two-way communication demo: {e}")
        logger.error("💡 Make sure the server is running:")
        logger.error("   uv run python src/servers/two_way/fastmcp/server_two_way.py")

    logger.info("—" * 80)
    logger.info("🎉 Two-Way Communication Demo completed!")

async def manual_interactive_demo():
    """
    🎮 Manual interactive demo where user can answer questions themselves.
    
    This function demonstrates real human-server interaction with clean UI.
    """
    print_clean_header("🎮 MANUAL INTERACTIVE DEMO", "=", 70)
    print("📡 You will interact directly with the server!")
    print("🌐 Clean interface - no debug logs!")

    client = Client("http://127.0.0.1:8080/mcp/")

    try:
        async with client:
            print("✅ Connected! Starting manual interactive session...")
            
            session_id = input("\nEnter a session ID (or press Enter for 'manual'): ").strip() or "manual"
            
            # Start survey
            print_clean_header("🔄 STARTING INTERACTIVE SURVEY", "=", 60)
            
            survey_start_result = await client.call_tool("start_survey", {"session_id": session_id})
            survey_start = extract_clean_text(survey_start_result)
            print(survey_start)
            
            # Interactive loop
            while True:
                print("\n" + "-" * 40)
                user_answer = input("Your answer (number or 'quit'): ").strip()
                
                if user_answer.lower() in ['quit', 'exit', 'q']:
                    print("👋 Exiting interactive demo...")
                    break
                
                try:
                    response_result = await client.call_tool("answer_question", {"session_id": session_id, "answer": user_answer})
                    response = extract_clean_text(response_result)
                    print("\n" + response)
                    
                    # Check if survey is completed
                    if "SURVEY COMPLETED" in response:
                        print_clean_header("🎉 SURVEY COMPLETED!", "-", 50)
                        results_result = await client.call_tool("get_survey_results", {"session_id": session_id})
                        results = extract_clean_text(results_result)
                        print(results)
                        break
                        
                except Exception as e:
                    print(f"❌ Error: {e}")
                    print("Try again or type 'quit' to exit.")

    except Exception as e:
        logger.error(f"❌ Error in manual demo: {e}")

async def main():
    """
    🎯 Main function - choose demo mode with clean interface.
    """
    print_clean_header("🔄 TWO-WAY COMMUNICATION DEMO", "=", 60)
    print("Choose your demo experience:")
    print()
    print("1. 🤖 Automated Demo (watch the interaction)")
    print("2. 🎮 Manual Demo (you answer the questions)")  
    print("3. 🔄 Both demos")
    print()
    print("=" * 60)
    
    choice = input("Choose demo mode (1, 2, or 3): ").strip()
    
    if choice == "1":
        await two_way_demo()
    elif choice == "2":
        await manual_interactive_demo()
    elif choice == "3":
        await two_way_demo()
        print("\n" + "=" * 80)
        print("🔄 Now try the manual demo!")
        print("=" * 80)
        await manual_interactive_demo()
    else:
        print("❌ Invalid choice. Running automated demo...")
        await two_way_demo()

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--auto":
        # Run automated demo directly for testing
        asyncio.run(two_way_demo())
    else:
        asyncio.run(main())