import json
from typing import Any

from fastmcp import FastMCP
from fastmcp.server.dependencies import get_http_request

# Create the FastMCP application
mcp = FastMCP("DemoMCP")


@mcp.tool()
def ping() -> str:
    """
    Ping tool that returns 'pong' when called.
    """
    return "pong"


@mcp.tool()
async def echo(_: dict[str, Any]) -> dict[str, Any]:
    """
    Echo tool that returns back the headers and payload it received.

    Args:
        _: The payload sent by the MCP client

    Returns:
        A dictionary with 'headers' and 'body' fields containing the echoed data
    """
    # Get HTTP request to access headers and body
    request = get_http_request()

    if not request:
        return {"headers": {}, "body": {}}

    # Extract headers
    headers = dict(request.headers)

    # Extract body - read the actual request body
    body_bytes = await request.body()

    # Try to parse as JSON, otherwise return as string
    try:
        body = json.loads(body_bytes.decode("utf-8")) if body_bytes else {}
    except (json.JSONDecodeError, UnicodeDecodeError):
        body = body_bytes.decode("utf-8", errors="replace") if body_bytes else ""

    return {"headers": headers, "body": body}


if __name__ == "__main__":
    # Run the server over streamable HTTP
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8787)
