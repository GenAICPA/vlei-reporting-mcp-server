"""VLEI Reporting Model Context Protocol (MCP) Server"""

from typing import Dict, Any
from mcp.server.fastmcp import FastMCP
from ._vlei_reporting_client import _request

server = FastMCP("VLEI Reporting API Server")

@server.tool()
def issue_credential(credential: Dict[str, Any]) -> Dict[str, Any]:
    """Issue a vLEI credential."""
    return _request("/issue/credential", json=credential)

@server.tool()
def revoke_credential(credential: Dict[str, Any]) -> Dict[str, Any]:
    """Revoke a vLEI credential."""
    return _request("/revocation/credential", json=credential)

@server.tool()
def request_presentation(presentation_request: Dict[str, Any]) -> Dict[str, Any]:
    """Request a presentation of a vLEI credential."""
    return _request("/request/presentation", json=presentation_request)

@server.tool()
def verify_presentation(presentation: Dict[str, Any]) -> Dict[str, Any]:
    """Verify a presentation of a vLEI credential."""
    return _request("/verify/presentation", json=presentation)

if __name__ == "__main__":
    server.run()
