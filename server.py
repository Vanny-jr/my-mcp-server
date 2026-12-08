from mcp.server import MCPServer

mcp = MCPServer("Test Server")

# The three primitives(Tools-the model controls it, (a function the model call to take an action e.g An API call, a database write)
#Resource-the applicaton controls it, (Data the host loads into the model's context e.g A file's contents, an API response))
# Prompt - The user controls it, (A reusable message template the user invokes by name e.g A slash command, a menu entry))

@mcp.tool()
def add(a: int , b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}"


@mcp.prompt()
def greet_user(name: str, style: str = "friendly") -> str:
    """Generate a greeting prompt"""
    return f"Write a {style} greeting for someone name {name}."


if __name__ == "__main__":
    mcp.run(transport="streamable-http", json_response=True)

# Host: Is the LLM application, Client: Lives insiee the host and speaks MCP,
# Server: is what i am building with the above SDK(Exposes things to clients never talks to model direclty)