# MCP SDK MCP Tool Server

## Overview

MCP SDK Template for creating an MCP Tool server .

## Installation

```bash
uv sync
```

## Configuration

Make a copy of `.env.example` and rename it to `.env`. Update the environment variables as needed.

## Usage


```bash
uv run --with mcp ./tool/server.py
```

Telemetry is enabled through the `opentelemetry-instrumentation-mcp` package