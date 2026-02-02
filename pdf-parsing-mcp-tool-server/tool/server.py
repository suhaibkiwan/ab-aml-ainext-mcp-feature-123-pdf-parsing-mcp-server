from typing import Any, Dict

from config import settings
from fastmcp import FastMCP
from opentelemetry.trace import Status, StatusCode
from otel import tracer

# --- 1. MCP SERVER INITIALIZATION ---

# Initialize the FastMCP server using the name from your standardized settings.
# mcp-sdk handles internal registration with the MCP based on this setup.
mcp_server = FastMCP(
    name=settings.TOOL_NAME,
    json_response=True,  # Standard setting for structured agent communication
    host="0.0.0.0",  # Listen on all interfaces
    port=settings.PORT,  # Use the port defined in settings
)


# =======================================================================
# 🟢 SECTION A: CORE TOOL DEFINITION (REQUIRED)
# =======================================================================

# This is the primary function of your service. All MCP servers must expose
# at least one Tool, Resource, or Prompt. A Tool is the most common starting point.

# Simple Example: A tool that adds two numbers.
# @mcp_server.tool()
# def add_numbers(a: int, b: int) -> int:
#     """Adds two integers."""
#     return a + b


@mcp_server.tool()
def new_core_tool(input_param_1: str, input_param_2: int) -> Dict[str, Any]:
    """
    REQUIRED: Update this docstring to describe the tool's purpose and usage for agents.

    Tools perform specific actions, calculations, or lookups.
    Ensure all parameters have type hints (e.g., str, int, float, list, dict).
    """
    # Start a new OpenTelemetry span for this tool execution
    with tracer.start_as_current_span(f"additive_inverse") as span:
        # Attach the tool name and input as metadata to the span
        span.set_attribute("tool_name", "new_core_tool")
        span.set_attribute("input_param_1", input_param_1)
        span.set_attribute("input_param_2", input_param_2)

        # --- ADD YOUR CORE TOOL LOGIC HERE ---
        result = "Implement your calculation or action here"

        # Attach the computed result to the span
        span.set_attribute("result", result)
        # Explicitly mark the span as successfully completed
        span.set_status(Status(StatusCode.OK))

        return {"status": "success", "result": result}


# =======================================================================
# 🟡 SECTION B: RESOURCE DEFINITION (OPTIONAL - REMOVE IF NOT NEEDED)
# =======================================================================

# Resources provide agents with access to static or dynamic data/state via a URI pattern.
# Only keep this section if your service is meant to expose organizational data/state.

# Simple Example: A resource that returns configuration data.
# @mcp_server.resource("config://{key}")
# def get_config(key: str) -> str:
#     """Returns a configuration value associated with the given key."""
#     return f"Value for {key}"


@mcp_server.resource("data_uri://{key}")
def optional_resource(key: str) -> Dict[str, Any]:
    """
    OPTIONAL: Update the URI pattern and docstring to expose a data resource.

    The pattern in the decorator (e.g., "data_uri://{key}") defines the agent's access method.
    If you don't need this, delete the entire function.
    """
    with tracer.start_as_current_span(f"optional_resource") as span:
        span.set_attribute("resoure", key)
        # --- ADD RESOURCE RETRIEVAL LOGIC HERE (e.g., Database lookup) ---
        return {"status": "data_retrieved", "uri_key": key}


# =======================================================================
# 🔵 SECTION C: PROMPT DEFINITION (OPTIONAL - REMOVE IF NOT NEEDED)
# =======================================================================

# Prompts are used to generate standardized, structured input strings for Large Language Models (LLMs).
# Only keep this section if your service is meant to host prompt templates.

# Simple Example: A prompt that generates a summary request.
# @mcp_server.prompt()
# def summary_prompt(document_type: str) -> str:
#     """Generates a prompt to summarize a specific document type."""
#     return f"Please summarize the key findings from the {document_type} report in 5 bullet points."


@mcp_server.prompt()
def optional_prompt(topic: str, style: str) -> str:
    """
    OPTIONAL: Update this to describe the LLM prompt generation task.

    This function should return the final, templated string that an agent will send to an LLM.
    If you don't need this, delete the entire function.
    """
    with tracer.start_as_current_span(f"optional_prompt") as span:
        span.set_attribute("resoure", topic)
        span.set_attribute("style", style)

        # --- ADD PROMPT TEMPLATING LOGIC HERE ---

        return f"Write a detailed, {style} analysis on the topic: {topic}."


# =======================================================================
# 🚀 MAIN EXECUTION
# =======================================================================

if __name__ == "__main__":
    print(f"Starting MCP Server: {settings.TOOL_NAME} on port {settings.PORT}")

    # This command starts the web server and automatically handles MCP registration.
    mcp_server.run(
        transport="streamable-http",  # Recommended transport for agents
    )
