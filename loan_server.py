from mcp.server.mcpserver import MCPServer

mcp = MCPServer("VGro Loan Helper")

LOANS = {
    "L202411AA0035": {"customer": "Lakshmi", "status": "Active", "next_due": "05 Jan 2027", "overdue_days": 0},
    "L202608AA0018": {"customer": "Meena",   "status": "Active", "next_due": "10 Dec 2026", "overdue_days": 9},
    "L202501AA0100": {"customer": "Lakshmi", "status": "Closed", "next_due": "-",           "overdue_days": 0},
}

@mcp.tool()
def loan_status(loan_id: str) -> dict:
    """Loan ID கொடுத்தால் அதன் status, அடுத்த due date, overdue நாட்கள் தரும்."""
    loan = LOANS.get(loan_id.strip().upper())
    if not loan:
        return {"error": f"{loan_id} என்ற loan இல்லை"}
    return {"loan_id": loan_id.upper(), **loan}

@mcp.tool()
def customer_loans(customer: str) -> list:
    """வாடிக்கையாளர் பெயர் கொடுத்தால், அவருடைய எல்லா loan-களையும் தரும்."""
    name = customer.strip().lower()
    return [{"loan_id": k, **v} for k, v in LOANS.items() if v["customer"].lower() == name]

@mcp.tool()
def overdue_loans() -> list:
    """Overdue ஆன எல்லா loan-களின் பட்டியல் தரும்."""
    return [{"loan_id": k, **v} for k, v in LOANS.items() if v["overdue_days"] > 0]

if __name__ == "__main__":
    mcp.run()
