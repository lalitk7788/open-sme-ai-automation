from mcp.server.fastmcp import FastMCP
from business import quotation, manufacturing_cost, low_stock
from zoho import read_records
mcp=FastMCP('Open SME AI Automation')
mcp.tool()(quotation)
mcp.tool()(manufacturing_cost)
mcp.tool()(low_stock)
@mcp.tool()
def zoho_books(resource: str, page: int = 1) -> dict:
    """Read one page of invoices, contacts or items from Zoho Books."""
    return read_records('books',resource,page)
@mcp.tool()
def zoho_crm(resource: str, page: int = 1) -> dict:
    """Read one page of Leads or Deals from Zoho CRM."""
    return read_records('crm',resource,page)
if __name__=='__main__': mcp.run(transport='stdio')
