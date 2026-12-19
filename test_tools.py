import asyncio
from loan_server import mcp

async def main():
    # 1. என்ன tools இருக்கின்றன? (Claude முதலில் இதைத்தான் கேட்கும்)
    tools = await mcp.list_tools()
    for t in tools:
        print("Tool:", t.name, "-", t.description)

    # 2. ஒரு tool-ஐ அழைப்பது (Claude செய்வது போல)
    result = await mcp.call_tool("loan_status", {"loan_id": "l202608aa0018"})
    print("\nபதில்:", result.content[0].text)

asyncio.run(main())