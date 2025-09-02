# 🌐 External APIs Module - Integration with External Knowledge Sources
# Enriches knowledge base with data from Wikipedia, ArXiv, and other sources

import httpx
import json
from typing import Dict, Any, List, Optional
from datetime import datetime
from fastmcp import FastMCP
from core import KnowledgeBase, WikipediaResult, ArxivPaper, ExternalEnrichment

# ═══════════════════════════════════════════════════════════════
# 🌐 API CLIENTS CONFIGURATION
# ═══════════════════════════════════════════════════════════════

class ExternalAPIClient:
    """
    Centralized client for external API calls
    
    Handles HTTP requests, timeouts, error handling, and rate limiting
    for all external knowledge sources.
    
    Architecture Note:
    This client provides a consistent interface for all external APIs
    and handles common concerns like timeouts and error recovery.
    """
    
    def __init__(self):
        self.timeout = 10.0  # 10 second timeout
        self.headers = {
            "User-Agent": "Knowledge-Assistant/1.0 (Educational Purpose)"
        }
    
    async def get(self, url: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Make HTTP GET request with error handling
        
        Args:
            url: Request URL
            params: Query parameters
            
        Returns:
            Response data or error info
        """
        try:
            async with httpx.AsyncClient(timeout=self.timeout, headers=self.headers) as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                
                # Handle JSON responses
                if response.headers.get("content-type", "").startswith("application/json"):
                    return {
                        "success": True,
                        "data": response.json(),
                        "status_code": response.status_code
                    }
                else:
                    return {
                        "success": True,
                        "data": response.text,
                        "status_code": response.status_code
                    }
                    
        except httpx.TimeoutException:
            return {"success": False, "error": "Request timeout", "status_code": 408}
        except httpx.HTTPError as e:
            return {"success": False, "error": f"HTTP error: {str(e)}", "status_code": getattr(e.response, 'status_code', 500)}
        except Exception as e:
            return {"success": False, "error": f"Unexpected error: {str(e)}", "status_code": 500}

# ═══════════════════════════════════════════════════════════════
# 🌐 EXTERNAL API TOOLS REGISTRATION
# ═══════════════════════════════════════════════════════════════

def register_external_api_tools(server: FastMCP, kb: KnowledgeBase):
    """
    Register external API integration tools
    
    These tools connect to external knowledge sources to enrich
    the local knowledge base with additional information.
    
    Architecture Note:
    External APIs should be used to supplement local knowledge,
    not replace it. They provide fresh, authoritative information.
    
    Args:
        server: FastMCP server instance
        kb: KnowledgeBase instance
    """
    
    client = ExternalAPIClient()
    
    # ═══════════════════════════════════════════════════════════════
    # 📖 WIKIPEDIA INTEGRATION
    # ═══════════════════════════════════════════════════════════════
    
    @server.tool()
    async def enrich_from_wikipedia(
        topic: str,
        language: str = "en",
        add_to_kb: bool = False
    ) -> Dict[str, Any]:
        """
        Fetch information from Wikipedia to enrich knowledge
        
        Retrieves Wikipedia articles and optionally adds them to
        the knowledge base as reference notes.
        
        Args:
            topic: Topic to search for on Wikipedia
            language: Wikipedia language code (en, es, fr, etc.)
            add_to_kb: Whether to add the content to knowledge base
            
        Returns:
            Wikipedia content and enrichment status
            
        Example:
            enrich_from_wikipedia("machine learning", add_to_kb=True)
        """
        try:
            # Wikipedia API endpoint
            wikipedia_url = f"https://{language}.wikipedia.org/api/rest_v1/page/summary/{topic}"
            
            result = await client.get(wikipedia_url)
            
            if not result["success"]:
                return {
                    "success": False,
                    "error": "Failed to fetch from Wikipedia",
                    "details": result["error"]
                }
            
            data = result["data"]
            
            # Extract relevant information
            wikipedia_info = WikipediaResult(
                title=data.get("title", topic),
                summary=data.get("extract", "No summary available"),
                url=data.get("content_urls", {}).get("desktop", {}).get("page", ""),
                categories=[]  # Would need additional API call for categories
            )
            
            response = {
                "success": True,
                "source": "Wikipedia",
                "data": {
                    "title": wikipedia_info.title,
                    "summary": wikipedia_info.summary,
                    "url": wikipedia_info.url,
                    "language": language
                }
            }
            
            # Optionally add to knowledge base
            if add_to_kb and wikipedia_info.summary:
                try:
                    note = kb.add_note(
                        title=f"Wikipedia: {wikipedia_info.title}",
                        content=wikipedia_info.summary,
                        type="reference",
                        tags=["wikipedia", "reference", topic.lower()],
                        references=[wikipedia_info.url]
                    )
                    
                    response["added_to_kb"] = True
                    response["note_id"] = note.id
                    
                except Exception as e:
                    response["added_to_kb"] = False
                    response["kb_error"] = str(e)
            
            return response
            
        except Exception as e:
            return {
                "success": False,
                "error": "Wikipedia enrichment failed",
                "details": str(e)
            }
    
    @server.tool()
    async def search_arxiv_papers(
        query: str,
        max_results: int = 5,
        category: str = None
    ) -> Dict[str, Any]:
        """
        Search academic papers on ArXiv
        
        Finds relevant academic papers to supplement knowledge
        with current research and scientific information.
        
        Args:
            query: Search query for papers
            max_results: Maximum papers to return (1-20)
            category: ArXiv category filter (cs.AI, cs.LG, etc.)
            
        Returns:
            List of relevant academic papers
            
        Example:
            search_arxiv_papers("neural networks", max_results=3, category="cs.LG")
        """
        try:
            max_results = min(max_results, 20)  # Cap at 20
            
            # ArXiv API parameters
            params = {
                "search_query": f"all:{query}",
                "start": 0,
                "max_results": max_results,
                "sortBy": "relevance",
                "sortOrder": "descending"
            }
            
            if category:
                params["search_query"] = f"cat:{category} AND all:{query}"
            
            result = await client.get("http://export.arxiv.org/api/query", params)
            
            if not result["success"]:
                return {
                    "success": False,
                    "error": "Failed to fetch from ArXiv",
                    "details": result["error"]
                }
            
            # Parse ArXiv XML response (simplified parsing)
            xml_content = result["data"]
            papers = []
            
            # In a real implementation, you'd use proper XML parsing
            # This is a simplified version for demo purposes
            if "entry>" in xml_content:
                # Extract basic information (would need proper XML parser)
                lines = xml_content.split("\\n")
                current_paper = {}
                
                for line in lines:
                    if "<title>" in line and "</title>" in line:
                        title = line.split("<title>")[1].split("</title>")[0].strip()
                        if title and len(title) > 10:  # Basic validation
                            current_paper["title"] = title
                    
                    elif "<summary>" in line:
                        summary_start = xml_content.find("<summary>", xml_content.find(line))
                        summary_end = xml_content.find("</summary>", summary_start)
                        if summary_start > -1 and summary_end > -1:
                            summary = xml_content[summary_start+9:summary_end].strip()
                            current_paper["summary"] = summary[:500] + "..." if len(summary) > 500 else summary
                    
                    if len(current_paper) >= 2:  # Has title and summary
                        papers.append(current_paper)
                        current_paper = {}
                        if len(papers) >= max_results:
                            break
            
            return {
                "success": True,
                "source": "ArXiv",
                "query": query,
                "total_found": len(papers),
                "papers": papers
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": "ArXiv search failed",
                "details": str(e)
            }
    
    @server.tool()
    async def get_current_news(
        topic: str,
        sources: List[str] = None
    ) -> Dict[str, Any]:
        """
        Get current news about a topic (Demo implementation)
        
        Note: This is a demo implementation. In production, you'd use
        services like NewsAPI, Google News API, or RSS feeds.
        
        Args:
            topic: Topic to search news for
            sources: Preferred news sources
            
        Returns:
            Recent news articles about the topic
        """
        # This is a mock implementation for demo purposes
        # In production, you'd integrate with actual news APIs
        
        mock_news = [
            {
                "title": f"Latest developments in {topic}",
                "summary": f"Recent advances and discussions about {topic} in the technology sector.",
                "source": "Tech News",
                "date": datetime.now().isoformat(),
                "url": "https://example.com/news/1"
            },
            {
                "title": f"{topic} industry trends",
                "summary": f"Market analysis and future predictions for {topic} applications.",
                "source": "Industry Reports",
                "date": datetime.now().isoformat(),
                "url": "https://example.com/news/2"
            }
        ]
        
        return {
            "success": True,
            "source": "News APIs (Mock)",
            "topic": topic,
            "articles": mock_news,
            "note": "This is a demo implementation. In production, integrate with real news APIs."
        }
    
    # ═══════════════════════════════════════════════════════════════
    # 🔄 KNOWLEDGE ENRICHMENT WORKFLOWS
    # ═══════════════════════════════════════════════════════════════
    
    @server.tool()
    async def comprehensive_enrichment(
        topic: str,
        include_wikipedia: bool = True,
        include_arxiv: bool = True,
        include_news: bool = False,
        auto_add_to_kb: bool = False
    ) -> Dict[str, Any]:
        """
        Perform comprehensive knowledge enrichment from multiple sources
        
        Combines information from Wikipedia, ArXiv, and news sources
        to provide a complete picture of a topic.
        
        Args:
            topic: Topic to enrich
            include_wikipedia: Include Wikipedia information
            include_arxiv: Include academic papers
            include_news: Include current news
            auto_add_to_kb: Automatically add findings to knowledge base
            
        Returns:
            Comprehensive enrichment results
            
        Example:
            comprehensive_enrichment("quantum computing", auto_add_to_kb=True)
        """
        enrichment_results = {
            "success": True,
            "topic": topic,
            "sources_used": [],
            "results": {},
            "added_to_kb": []
        }
        
        # Wikipedia enrichment
        if include_wikipedia:
            try:
                wiki_result = await enrich_from_wikipedia(topic, add_to_kb=auto_add_to_kb)
                enrichment_results["sources_used"].append("Wikipedia")
                enrichment_results["results"]["wikipedia"] = wiki_result
                
                if auto_add_to_kb and wiki_result.get("added_to_kb"):
                    enrichment_results["added_to_kb"].append(f"Wikipedia note: {wiki_result.get('note_id')}")
                    
            except Exception as e:
                enrichment_results["results"]["wikipedia"] = {"error": str(e)}
        
        # ArXiv papers
        if include_arxiv:
            try:
                arxiv_result = await search_arxiv_papers(topic, max_results=3)
                enrichment_results["sources_used"].append("ArXiv")
                enrichment_results["results"]["arxiv"] = arxiv_result
                
                # Optionally add papers to KB
                if auto_add_to_kb and arxiv_result.get("success") and arxiv_result.get("papers"):
                    for paper in arxiv_result["papers"][:2]:  # Add top 2 papers
                        try:
                            note = kb.add_note(
                                title=f"Research: {paper.get('title', 'Untitled')}",
                                content=paper.get('summary', 'No summary available'),
                                type="research",
                                tags=["arxiv", "research", topic.lower()],
                                references=[]
                            )
                            enrichment_results["added_to_kb"].append(f"ArXiv paper: {note.id}")
                        except Exception as e:
                            pass  # Continue with other papers
                            
            except Exception as e:
                enrichment_results["results"]["arxiv"] = {"error": str(e)}
        
        # Current news
        if include_news:
            try:
                news_result = await get_current_news(topic)
                enrichment_results["sources_used"].append("News")
                enrichment_results["results"]["news"] = news_result
                
            except Exception as e:
                enrichment_results["results"]["news"] = {"error": str(e)}
        
        # Summary
        successful_sources = len([r for r in enrichment_results["results"].values() if r.get("success")])
        enrichment_results["summary"] = {
            "sources_attempted": len(enrichment_results["sources_used"]),
            "sources_successful": successful_sources,
            "notes_added": len(enrichment_results["added_to_kb"])
        }
        
        return enrichment_results
    
    @server.tool()
    async def validate_external_references(
        note_id: str
    ) -> Dict[str, Any]:
        """
        Validate and update external references in a note
        
        Checks if URLs and references in a note are still valid
        and accessible.
        
        Args:
            note_id: ID of note to validate
            
        Returns:
            Validation results for all references
        """
        note = kb.get_note(note_id)
        
        if not note:
            return {
                "success": False,
                "error": "Note not found",
                "note_id": note_id
            }
        
        if not note.references:
            return {
                "success": True,
                "note_id": note_id,
                "message": "No references to validate"
            }
        
        validation_results = {
            "success": True,
            "note_id": note_id,
            "note_title": note.title,
            "total_references": len(note.references),
            "results": []
        }
        
        # Validate each reference
        for ref in note.references:
            if ref.startswith("http"):
                # Validate URL
                result = await client.get(ref)
                validation_results["results"].append({
                    "url": ref,
                    "status": "valid" if result["success"] else "invalid",
                    "status_code": result.get("status_code"),
                    "error": result.get("error") if not result["success"] else None
                })
            else:
                # Non-URL reference
                validation_results["results"].append({
                    "reference": ref,
                    "status": "non_url",
                    "note": "Cannot validate non-URL references"
                })
        
        # Summary
        valid_count = len([r for r in validation_results["results"] if r.get("status") == "valid"])
        validation_results["summary"] = {
            "valid": valid_count,
            "invalid": len(validation_results["results"]) - valid_count,
            "validation_percentage": (valid_count / len(validation_results["results"]) * 100) if validation_results["results"] else 0
        }
        
        return validation_results
    
    print(f"🌐 Registered {5} external API integration tools")