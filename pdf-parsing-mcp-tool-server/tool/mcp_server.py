from __future__ import annotations
import asyncio
import re
from typing import Any, Dict, Optional

from mcp.server.fastmcp import FastMCP

from app.core.config import settings  
from app.parser.parser import parser   
from app.parser.pdf_parser import PDFParser
from app.Document_ai import get_document_ai_client 

mcp = FastMCP(getattr(settings, "PDF_Parsing", "pdf-parsing-mcp"))

def _run(coro):
    return asyncio.run(coro)

@mcp.tool()
def parse_url_from_query(query: str) -> Dict[str, Any]:

    match = re.search(r'https?://\S+', query)
    if not match:
        raise ValueError("No URL found in the query")
    url = match.group(0)

    async def _parse_url(url: str) -> Any:
        client = get_document_ai_client()

        processed_content, content_type = await parser(url)

        if content_type == "application/pdf" and processed_content is not None:
            pdf_parser = PDFParser()
            processed_content = await pdf_parser.parse(
                project_id=settings.DOCUMENT_AI_PROJECT_ID,
                location=settings.DOCUMENT_AI_LOCATION,
                processor_id=settings.DOCUMENT_AI_PROCESSOR_ID,
                content=processed_content,
                pages_per_request=settings.DOCUMENT_AI_PAGES_PER_REQUEST,
                max_pages_to_process=settings.DOCUMENT_AI_MAX_PAGES_TO_PROCESS_GOOGLE,
            )

        return processed_content, content_type

    content, content_type = _run(_parse_url(url))

    return {
        "url": url,
        "content": content,
        "content_type": content_type
    }

if __name__ == "__main__":
    mcp.run()
