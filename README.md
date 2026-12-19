# VGro Loan Helper – MCP Server

A small **MCP (Model Context Protocol) server** in Python that gives an AI assistant
(Claude) read-only tools to look up loan information.

Built while learning MCP. All data is **fake sample data** – no real customer information.

## Tools

| Tool | What it does |
|---|---|
| `loan_status(loan_id)` | Status, next due date and overdue days of one loan |
| `customer_loans(customer)` | All loans of a customer |
| `overdue_loans()` | All loans that are overdue |

## Example

> **You:** Which loans are overdue?
> **Claude:** *(calls `overdue_loans`)* One loan is overdue: L202608AA0018 (Meena), 9 days.

## Run it

```bash
pip install "mcp[cli]"      # tested with mcp 2.4
python test_tools.py        # lists the tools and calls one, without Claude
```

## Connect to Claude Code

Add a `.mcp.json` in the project folder (change the path to yours):

```json
{
  "mcpServers": {
    "vgro-loan": {
      "command": "python",
      "args": ["D:\\ai-learning\\mcp-loan\\loan_server.py"]
    }
  }
}
```

## What I learned

- `@mcp.tool()` turns a Python function into a tool the AI can call; the docstring tells the AI **when** to use it.
- Without the right tool, the AI looks for other ways (e.g. reading the source file) – so the tools decide what it can do.
- Claude Code permission modes (Auto / Manual) and **deny rules** control what the AI may read or run.
- mcp 2.x renamed `FastMCP` to `MCPServer`.