from mcp.server.fastmcp import FastMCP
from mcp_server.tools import calculate_score, save_report, get_current_date

mcp = FastMCP("AI chief of staff MCP Server")

@mcp.tool()
def competitor_score(features:int,  enterprise:int, risk:int)->float:
    """
    Calculate the competitor score based on features, enterprise, and risk.
    """
    return calculate_score(features, enterprise, risk)

@mcp.tool()
def write_report(filename:str, content:str)->dict:
    """
    Save the report content to a file with the given filename.
    """
    return save_report(filename, content)

@mcp.tool()
def current_date()->str:
    """
    Get the current date and time in the format YYYY-MM-DD HH:MM:SS.
    """
    return get_current_date()

if __name__ == "__main__":
    mcp.run()
