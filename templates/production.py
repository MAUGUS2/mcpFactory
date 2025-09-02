# 🚀 Production-Ready MCP Server - Complete Template
# Copy this template for full-featured servers with all MCP capabilities

# ═══════════════════════════════════════════════════════════════
# 📦 IMPORTS & SETUP
# ═══════════════════════════════════════════════════════════════
from fastmcp import FastMCP
from pydantic import BaseModel
from typing import Dict, Any, List
import httpx
import asyncio
import logging

# ═══════════════════════════════════════════════════════════════
# ⚙️ CONFIGURATION
# ═══════════════════════════════════════════════════════════════
SERVER_NAME = "MY_PRODUCTION_SERVER"  # Change this to your server name
SERVER_DESCRIPTION = "A production-ready MCP server"  # Describe what your server does
SERVER_PORT = 8080  # Change if port is already in use

# Logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastMCP server
server = FastMCP(SERVER_NAME)

# ═══════════════════════════════════════════════════════════════
# 📋 DATA MODELS
# ═══════════════════════════════════════════════════════════════

class UserData(BaseModel):
    """Data model for user information"""
    name: str
    email: str = ""
    preferences: Dict[str, Any] = {}

class APIResponse(BaseModel):
    """Data model for API responses"""
    success: bool
    data: Any
    message: str = ""

# ═══════════════════════════════════════════════════════════════
# 🗂️ SESSION MANAGEMENT
# ═══════════════════════════════════════════════════════════════

# Global sessions storage - use database/Redis in production
sessions: Dict[str, Dict[str, Any]] = {}

def initialize_session(user_id: str) -> Dict[str, Any]:
    """
    Initialize or get existing session for a user
    
    Args:
        user_id: Unique identifier for the user
        
    Returns:
        Dict containing user session data
    """
    if user_id not in sessions:
        sessions[user_id] = {
            "data": {},
            "step": 0,
            "created": True
        }
        logger.info(f"New session created for user: {user_id}")
    
    return sessions[user_id]

# ═══════════════════════════════════════════════════════════════
# 🛠️ TOOLS SECTION
# ═══════════════════════════════════════════════════════════════

@server.tool()
async def basic_tool(message: str) -> str:
    """
    Example basic tool with error handling
    
    Args:
        message: Input message to process
        
    Returns:
        str: Processed message
    """
    try:
        # Your logic here
        result = f"Processed: {message}"
        logger.info(f"Basic tool executed successfully with: {message}")
        return result
    
    except Exception as e:
        logger.error(f"Error in basic_tool: {str(e)}")
        return f"Error processing message: {str(e)}"

@server.tool()
async def interactive_tool(user_id: str, response: str = None) -> str:
    """
    Interactive tool that can ask questions back to users
    
    Args:
        user_id: Unique identifier for the user
        response: User's response to previous question (optional)
        
    Returns:
        str: Response or next question for the user
    """
    try:
        session = initialize_session(user_id)
        
        # Implement your interactive logic here
        if session["step"] == 0:
            session["step"] = 1
            return server.ask_user(user_id, "What would you like to do?")
        
        # Process user response
        if response:
            session["data"]["last_response"] = response
            return f"You said: {response}. Thanks for the input!"
        
        return "Interactive session ready. Provide a response to continue."
    
    except Exception as e:
        logger.error(f"Error in interactive_tool: {str(e)}")
        return f"Error in interactive session: {str(e)}"

@server.tool()
async def external_api_tool(endpoint: str) -> Dict[str, Any]:
    """
    Example tool that calls external APIs
    
    Args:
        endpoint: API endpoint to call
        
    Returns:
        Dict containing API response data
    """
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(endpoint, timeout=10.0)
            response.raise_for_status()
            
            result = {
                "success": True,
                "status_code": response.status_code,
                "data": response.json() if response.headers.get("content-type", "").startswith("application/json") else response.text
            }
            
            logger.info(f"External API call successful: {endpoint}")
            return result
            
    except httpx.TimeoutException:
        logger.error(f"Timeout calling API: {endpoint}")
        return {"success": False, "error": "Request timeout"}
    
    except httpx.HTTPError as e:
        logger.error(f"HTTP error calling API {endpoint}: {str(e)}")
        return {"success": False, "error": f"HTTP error: {str(e)}"}
    
    except Exception as e:
        logger.error(f"Unexpected error calling API {endpoint}: {str(e)}")
        return {"success": False, "error": f"Unexpected error: {str(e)}"}

# ═══════════════════════════════════════════════════════════════
# 📁 RESOURCES SECTION
# ═══════════════════════════════════════════════════════════════

@server.resource("myapp://data/{item_id}")
async def get_data_resource(item_id: str) -> str:
    """
    Example resource for accessing data
    
    Args:
        item_id: Unique identifier for the data item
        
    Returns:
        str: Data content
    """
    try:
        # Implement your data access logic here
        data = f"Data content for item: {item_id}"
        logger.info(f"Resource accessed: {item_id}")
        return data
    
    except Exception as e:
        logger.error(f"Error accessing resource {item_id}: {str(e)}")
        return f"Error accessing resource: {str(e)}"

@server.resource("myapp://config/{config_key}")
async def get_config_resource(config_key: str) -> str:
    """
    Example resource for configuration access
    
    Args:
        config_key: Configuration key to retrieve
        
    Returns:
        str: Configuration value
    """
    try:
        # Implement your configuration logic here
        configs = {
            "app_name": SERVER_NAME,
            "version": "1.0.0",
            "debug": "false"
        }
        
        value = configs.get(config_key, "Configuration not found")
        logger.info(f"Configuration accessed: {config_key}")
        return value
    
    except Exception as e:
        logger.error(f"Error accessing config {config_key}: {str(e)}")
        return f"Error accessing configuration: {str(e)}"

# ═══════════════════════════════════════════════════════════════
# 💬 PROMPTS SECTION
# ═══════════════════════════════════════════════════════════════

@server.prompt("analysis-prompt")
async def analysis_prompt(topic: str = "general", detail_level: str = "medium") -> List[Dict]:
    """
    Example prompt template for analysis tasks
    
    Args:
        topic: Topic to analyze
        detail_level: Level of detail (basic, medium, detailed)
        
    Returns:
        List of prompt messages
    """
    try:
        detail_instructions = {
            "basic": "Provide a brief overview",
            "medium": "Provide a comprehensive analysis", 
            "detailed": "Provide an in-depth analysis with examples"
        }
        
        instruction = detail_instructions.get(detail_level, "Provide a comprehensive analysis")
        
        messages = [
            {
                "role": "system",
                "content": f"You are an expert analyst. {instruction} of the given topic."
            },
            {
                "role": "user", 
                "content": f"Please analyze: {topic}"
            }
        ]
        
        logger.info(f"Analysis prompt generated for topic: {topic}")
        return messages
    
    except Exception as e:
        logger.error(f"Error generating analysis prompt: {str(e)}")
        return [{"role": "system", "content": "Error generating prompt"}]

# ═══════════════════════════════════════════════════════════════
# 🎲 SAMPLING SECTION
# ═══════════════════════════════════════════════════════════════

@server.sampling()
async def creative_sampling(prompt: str, creativity: str = "balanced") -> Dict:
    """
    Example sampling configuration for creative tasks
    
    Args:
        prompt: The prompt to process
        creativity: Creativity level (conservative, balanced, creative)
        
    Returns:
        Dict containing sampling parameters
    """
    try:
        creativity_settings = {
            "conservative": {"temperature": 0.3, "max_tokens": 200},
            "balanced": {"temperature": 0.7, "max_tokens": 400},
            "creative": {"temperature": 0.9, "max_tokens": 600}
        }
        
        settings = creativity_settings.get(creativity, creativity_settings["balanced"])
        
        sampling_config = {
            "prompt": prompt,
            "temperature": settings["temperature"],
            "max_tokens": settings["max_tokens"],
            "top_p": 0.9,
            "frequency_penalty": 0.1
        }
        
        logger.info(f"Creative sampling configured with {creativity} creativity")
        return sampling_config
    
    except Exception as e:
        logger.error(f"Error configuring sampling: {str(e)}")
        return {"prompt": prompt, "temperature": 0.7, "max_tokens": 200}

# ═══════════════════════════════════════════════════════════════
# 🏃 SERVER STARTUP
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print(f"🚀 Starting {SERVER_NAME}...")
    print(f"📡 Server will be available at: http://127.0.0.1:{SERVER_PORT}/mcp/")
    print("🔍 Connect with MCP Inspector using 'Streamable HTTP' transport")
    print("💡 This template includes: Tools, Resources, Prompts, Sampling, Sessions")
    
    # Start the server
    server.run(port=SERVER_PORT)