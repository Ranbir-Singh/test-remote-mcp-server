from fastmcp import FastMCP 
import random 
import json

# 1. Create a FastMCP server instance 
mcp = FastMCP("Simple calculator Server") 
 
@mcp.tool() 
def roll_dice(num_dice: int = 1) -> str: 
   """Rolls a specified number of dice (1-6) and returns the results.""" 
   results = [random.randint(1, 6) for _ in range(num_dice)] 
   return f"You rolled: {results}" 
 
@mcp.tool() 
def add_numbers(a: int, b: int) -> int: 
   """Adds two integers together.""" 
   return a + b 

# Resource: Server information
@mcp.resource("info://server")
def server_info() -> str:
    """Get information about this server."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add_numbers", "roll_dice"],
        "author": "Your Name"
    }

    return json.dumps(info, indent=2)

if __name__ == "__main__": 
   #mcp.run()   #in fastmcp it means stdio
   mcp.run(transport="http", host="0.0.0.0", port=8000)  # Run the server using HTTP transport on localhost:5000

   ###Here's what it does: 
   # __name__ is a special built-in variable that Python automatically sets 
   # When you run a Python file directly (e.g., python main.py), __name__ gets set to "__main__" 
   # When you import the file as a module (e.g., import main), __name__ gets set to the module name ("main") 
   # 
   # The if __name__ == "__main__": block ensures that the code inside it (in your case, mcp.run()) only executes when the file is run as a standalone script, not when it's imported by another module

