# 🧠 Personal Knowledge Assistant - Complete MCP Server
# Demonstrates ALL MCP capabilities: Tools, Resources, Prompts, Sampling, Two-Way Communication

"""
═══════════════════════════════════════════════════════════════
🎯 PERSONAL KNOWLEDGE ASSISTANT - COMPREHENSIVE MCP EXAMPLE
═══════════════════════════════════════════════════════════════

This server showcases EVERY MCP capability in a real-world scenario:

🛠️  TOOLS: 14 knowledge management tools
📁 RESOURCES: 7 knowledge access resources  
💬 PROMPTS: 6 LLM prompt templates
🎲 SAMPLING: 7 generation configurations
🔄 TWO-WAY: 3 interactive conversation tools
🌐 EXTERNAL APIs: 5 external data integration tools

Architecture Highlights:
- Modular design with separated concerns
- Clean data models with Pydantic validation
- Session management for multi-user support
- Error handling and logging throughout
- Production-ready patterns and best practices

Use Cases Demonstrated:
- Personal knowledge management
- Interactive learning sessions
- Knowledge gap analysis
- External source integration
- Conversational AI assistance

═══════════════════════════════════════════════════════════════
"""

# ═══════════════════════════════════════════════════════════════
# 📦 IMPORTS & SETUP
# ═══════════════════════════════════════════════════════════════

import logging
import asyncio
from pathlib import Path
from fastmcp import FastMCP

# Core components
from core import KnowledgeBase, load_sample_data
from core.session_manager import session_manager

# Modular components
from modules.tools import register_tools
from modules.resources import register_resources
from modules.prompts import register_prompts
from modules.sampling import register_sampling
from modules.interactive import register_interactive_tools
from modules.external_apis import register_external_api_tools

# ═══════════════════════════════════════════════════════════════
# ⚙️ SERVER CONFIGURATION
# ═══════════════════════════════════════════════════════════════

SERVER_NAME = "Personal Knowledge Assistant"
SERVER_DESCRIPTION = """
🧠 Personal Knowledge Assistant - Complete MCP Server Showcase

A comprehensive demonstration of ALL MCP capabilities through a practical
knowledge management system that helps users store, organize, search, and
interact with their personal knowledge base.

Key Features:
• 🗃️  Complete knowledge management (CRUD operations)
• 🔍 Advanced search with filters and relevance scoring
• 🎓 Interactive learning sessions with two-way communication
• 📚 Automated study plan generation
• 🌐 External knowledge enrichment (Wikipedia, ArXiv)
• 💬 AI-powered prompts for content generation
• 🎲 Intelligent sampling configurations
• 📊 Knowledge analytics and insights

This server demonstrates production-ready MCP patterns including:
- Clean architecture with separated modules
- Error handling and logging
- Session management for multiple users
- External API integration
- Data validation and type safety
"""

SERVER_PORT = 8080

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ═══════════════════════════════════════════════════════════════
# 🚀 SERVER INITIALIZATION
# ═══════════════════════════════════════════════════════════════

def create_knowledge_assistant_server():
    """
    Create and configure the complete knowledge assistant server
    
    This function initializes all components and registers all MCP capabilities.
    
    Returns:
        Configured FastMCP server instance
    """
    
    # Initialize FastMCP server
    server = FastMCP(SERVER_NAME)
    
    print(f"🚀 Initializing {SERVER_NAME}...")
    print(f"📝 {SERVER_DESCRIPTION.strip()}")
    
    # Initialize knowledge base
    data_dir = Path(__file__).parent / "data"
    kb = KnowledgeBase(str(data_dir))
    
    # Load sample data if knowledge base is empty
    if kb.get_statistics().total_notes == 0:
        print("📊 Loading sample data...")
        load_sample_data(kb)
    
    # Register all MCP capabilities
    print("\n🔧 Registering MCP capabilities:")
    
    # 1. Tools - Actions users can perform
    register_tools(server, kb)
    
    # 2. Resources - Direct access to data
    register_resources(server, kb)
    
    # 3. Prompts - LLM templates
    register_prompts(server, kb)
    
    # 4. Sampling - Generation configurations
    register_sampling(server, kb)
    
    # 5. Interactive Tools - Two-way communication
    register_interactive_tools(server, kb)
    
    # 6. External APIs - External data integration
    register_external_api_tools(server, kb)
    
    # Add server info tool
    @server.tool()
    async def get_server_info() -> dict:
        """
        Get comprehensive information about this MCP server
        
        Provides details about capabilities, statistics, and usage examples.
        
        Returns:
            Complete server information and statistics
        """
        # Get knowledge base stats
        stats = kb.get_statistics()
        
        # Get session information
        active_sessions = session_manager.get_active_sessions()
        
        return {
            "server_name": SERVER_NAME,
            "description": "Complete MCP capabilities demonstration",
            "version": "1.0.0",
            "capabilities": {
                "tools": 17,  # Including this info tool
                "resources": 7,
                "prompts": 6,
                "sampling_configs": 7,
                "interactive_tools": 3,
                "external_apis": 5
            },
            "knowledge_base": {
                "total_notes": stats.total_notes,
                "notes_by_type": stats.notes_by_type,
                "top_tags": dict(stats.top_tags[:5])
            },
            "sessions": {
                "active_users": len(active_sessions),
                "session_details": active_sessions
            },
            "usage_examples": {
                "basic_usage": "add_note(title='My Note', content='Content here')",
                "search": "search_knowledge(query='machine learning', limit=5)",
                "interactive": "guided_learning_session(user_id='student1')",
                "resources": "knowledge://topics/python",
                "enrichment": "enrich_from_wikipedia('artificial intelligence')"
            },
            "api_documentation": {
                "tools": "All available actions for knowledge management",
                "resources": "Direct URI-based access to knowledge (knowledge://...)",
                "prompts": "Templates for LLM content generation",
                "sampling": "Generation parameter configurations",
                "interactive": "Two-way conversational tools",
                "external": "Integration with Wikipedia, ArXiv, and news"
            }
        }
    
    # Success message
    total_capabilities = 17 + 7 + 6 + 7 + 3 + 5  # Tools + Resources + Prompts + Sampling + Interactive + External
    print(f"\n✅ Successfully registered {total_capabilities} MCP capabilities!")
    print(f"📊 Knowledge Base: {kb.get_statistics().total_notes} notes loaded")
    print(f"🔗 Server ready for Streamable-HTTP with two-way communication!")
    
    return server

# ═══════════════════════════════════════════════════════════════
# 🏃 SERVER STARTUP
# ═══════════════════════════════════════════════════════════════

def main():
    """
    Main server startup function
    
    Initializes and runs the knowledge assistant server with all capabilities.
    """
    
    try:
        # Create server
        server = create_knowledge_assistant_server()
        
        print(f"\n🎯 Starting {SERVER_NAME}...")
        print("🔍 Connect with MCP Inspector using:")
        print(f"   Transport: Streamable HTTP")
        print(f"   URL: http://127.0.0.1:{SERVER_PORT}/mcp/")
        print(f"   🎉 FastMCP 2.11.3 with REAL two-way communication!")
        
        print("\n💡 Quick Start Examples:")
        print("   • get_server_info() - Server capabilities overview")
        print("   • add_note(title='Test', content='My first note')")
        print("   • search_knowledge(query='your topic')")
        print("   • guided_learning_session(user_id='me')")
        print("   • knowledge://stats - View knowledge statistics")
        print("   • enrich_from_wikipedia('machine learning')")
        
        print(f"\n🚀 Server starting on port {SERVER_PORT} with Streamable-HTTP...")
        
        # FastMCP 2.11.3: Native streamable-http support with two-way communication!
        # This provides REAL bidirectional communication for MCP Inspector
        server.run(
            transport="streamable-http",
            port=SERVER_PORT,
            host="127.0.0.1"
        )
        
    except KeyboardInterrupt:
        print("\n👋 Server shutdown by user")
        logger.info("Server stopped by user")
        
    except Exception as e:
        print(f"\n❌ Server error: {e}")
        logger.error(f"Server startup failed: {e}")
        raise

# ═══════════════════════════════════════════════════════════════
# 📋 DEVELOPMENT NOTES
# ═══════════════════════════════════════════════════════════════

"""
🔧 DEVELOPMENT WORKFLOW:

1. **Testing the Server:**
   cd src/servers/knowledge_assistant/
   uv run python server.py

2. **Using MCP Inspector:**
   ./scripts/start-inspector.sh
   Connect: Streamable HTTP -> http://127.0.0.1:8080/mcp/

3. **Basic Testing Sequence:**
   - get_server_info() - Overview
   - add_note() - Add some knowledge
   - search_knowledge() - Test search
   - knowledge://stats - View stats
   - guided_learning_session() - Try interactive

4. **Advanced Testing:**
   - create_study_plan() - Generate learning path
   - enrich_from_wikipedia() - External data
   - Use prompt templates for content generation
   - Test sampling configurations

🏗️ ARCHITECTURE HIGHLIGHTS:

• **Separation of Concerns**: Each module handles specific MCP features
• **Data Models**: Pydantic validation ensures type safety
• **Error Handling**: Comprehensive error handling throughout
• **Session Management**: Multi-user support with automatic cleanup
• **External Integration**: Real API calls with proper error handling
• **Production Patterns**: Logging, configuration, modular design

🎯 EDUCATIONAL VALUE:

This server demonstrates:
- How to structure a complex MCP server
- Best practices for each MCP capability
- Real-world error handling and edge cases
- How to combine multiple MCP features
- Production-ready architecture patterns
- Extensive documentation and code comments

Perfect for learning MCP development and as a foundation for your own projects!
"""

# ═══════════════════════════════════════════════════════════════
# 🏃 ENTRY POINT
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    main()