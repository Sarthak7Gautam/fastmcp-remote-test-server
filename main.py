from fastmcp import FastMCP

mcp = FastMCP(name = 'Remote Test Server')

@mcp.tool
def add_numbers(a:int,b:int)->int:
    """This function adds two numbers"""
    return a+b

if __name__ == "__main__":
    mcp.run(transport = 'http',host = '0.0.0.0',port=8000)
