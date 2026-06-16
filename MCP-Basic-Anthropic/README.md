# Agentic AI Chat with Anthropic MCP

A powerful, context-aware Command Line Interface (CLI) chat application powered by Anthropic's Claude and the **Model Context Protocol (MCP)**. 

This project bridges the gap between local resources and advanced LLMs, allowing Claude to seamlessly read, extract, and format local documents (like PDFs, Markdown, and Word files) directly from the terminal. Built as an extension of the Anthropic educational course, this application features custom command routing, robust message schema parsing, and ultra-fast dependency management.

## Key Features

* **Model Context Protocol (MCP) Integration:** Connects Claude to local data sources using an architecture designed for AI agents.
* **Custom CLI Commands (`/format`):** Built-in command interception that locally processes specific directives (like formatting documents) before intelligently routing the extracted context to Claude.
* **Smart Context Injection:** Use `@` mentions or `/` commands to inject entire document contexts into the prompt history without overwhelming the terminal output.
* **Robust Object Parsing:** Seamlessly translates complex MCP Pydantic objects (`PromptMessage`, `TextContent`) into strict Anthropic API-compatible JSON arrays.
* **Lightning Fast:** Managed entirely with `uv`, the extremely fast Python package and project manager written in Rust.


### Supported Commands

* **Standard Chatting:** Type any prompt to converse with Claude naturally.
* **Context Injection:** Type `@filename.md` to reference a document within your prompt. The app will fetch the resource and feed it to Claude seamlessly.
* **Formatting Command:** Type `/format filename.pdf` to trigger the local server to fetch the raw prompt payload, parse the Pydantic schema, and pass the exact text to Claude for direct action.


## What I Learned

Building this application provided deep, hands-on experience with AI agent architecture:

* **MCP Server-Client Handshakes:** Managing how local SDKs fetch and wrap data.
* **Data Serialization:** Debugging and resolving strict type constraints between Anthropic's API requirements (valid arrays/strings) and local Pydantic objects.
* **Control Flow:** Designing asynchronous pipelines that decide when to handle a command locally versus when to dispatch a request to the LLM.


## Acknowledgments

This project was built and expanded upon as part of the official **Anthropic AI / MCP Educational Course**.