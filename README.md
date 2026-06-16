# My MCP Development Workspace

Welcome to my centralized development workspace for exploring and building with Anthropic's **Model Context Protocol (MCP)**. This repository serves as a portfolio of my progression through advanced AI agent architectures, custom server implementations, and context routing.

##  Repository Structure

This workspace is managed using `uv` workspaces. Each subdirectory contains a self-contained project or course module:

* **[MCP-Basic-Anthropic](./MCP-Basic-Anthropic):** A context-aware CLI chat interface built during the official Anthropic MCP training. Features custom asynchronous pipeline interceptions, Pydantic object serialization for Anthropic schema compliance, and automatic `@` document injection.

## Getting Started

This repository uses [uv](https://github.com/astral-sh/uv) for lightning-fast, reproducible dependency management.

To sync the entire workspace and all its sub-packages at once, simply run from the root:
```bash
uv sync