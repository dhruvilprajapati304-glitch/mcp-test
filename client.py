# with user input :
import sys, os, asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

FILE = r"C:\Users\DHRUVIL PRAJAPATI\OneDrive\Desktop\GEN_AI\MCP Server"
server = StdioServerParameters(command=sys.executable,args=[os.path.join(FILE, "server.py")])

async def _call() -> str:
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("Tools :", [t.name for t in tools.tools])
            while True:
                name = input("Enter tool name (or 'exit' to quit): ")
                if name.lower() == 'exit':
                    break
                
                if name == "add":
                    a = int(input("Enter first number (a): "))
                    b = int(input("Enter second number (b): "))
                    args = {"a": a, "b": b}
                
                elif name == "subtract":
                    a = int(input("Enter first number (a): "))
                    b = int(input("Enter second number (b): "))
                    args = {"a": a, "b": b}
                
                elif name == "multiply":
                    a = int(input("Enter first number (a): "))
                    b = int(input("Enter second number (b): "))
                    args = {"a": a, "b": b}
                
                elif name == "greet":
                    name_input = input("Enter name: ")
                    args = {"name": name_input}
                    
                else:
                    print("Invalid tool name. Please try again.")
                    continue
                result = await session.call_tool(name, args)
                print(f"{name} result:", result.content[0].text)                

asyncio.run(_call())
















# multiple tools with single session:
# import sys, os, asyncio
# from mcp import ClientSession, StdioServerParameters
# from mcp.client.stdio import stdio_client

# FILE = r"C:\Users\DHRUVIL PRAJAPATI\OneDrive\Desktop\GEN_AI\MCP Server"
# server = StdioServerParameters(command=sys.executable,args=[os.path.join(FILE, "server.py")])

# async def _call() -> str:
#     async with stdio_client(server) as (read, write):
#         async with ClientSession(read, write) as session:
#             await session.initialize()
#             tools = await session.list_tools()
#             print("Tools :", [t.name for t in tools.tools])
            
#             result1 = await session.call_tool("add", {"a": 5, "b": 3})
#             print("add(5, 3) =", result1.content[0].text)

#             result2 = await session.call_tool("subtract", {"a": 10, "b": 4})
#             print("subtract(10, 4) =", result2.content[0].text)

#             result3 = await session.call_tool("multiply", {"a": 6, "b": 7})
#             print("multiply(6, 7) =", result3.content[0].text)

#             result4 = await session.call_tool("greet", {"name": "Dhruvil"})
#             print("greet =", result4.content[0].text)

# asyncio.run(_call())







# normal nasic
# import sys, os, asyncio
# from mcp import ClientSession, StdioServerParameters
# from mcp.client.stdio import stdio_client

# FILE = r"C:\Users\DHRUVIL PRAJAPATI\OneDrive\Desktop\GEN_AI\MCP Server"
# server = StdioServerParameters(command=sys.executable,args=[os.path.join(FILE, "server.py")])

# async def _call(name: str, args: dict) -> str:
#     async with stdio_client(server) as (read, write):
#         async with ClientSession(read, write) as session:
#             await session.initialize()
#             tools = await session.list_tools()
#             print("Tools :", [t.name for t in tools.tools])
#             result = await session.call_tool(name, args)
#             print("Result :", result)
#             return result.content[0].text

# def call_tool(name: str, args: dict) -> str:
#     return asyncio.run(_call(name, args))

# print("add(5, 3) =", call_tool("add", {"a": 5, "b": 3}))
# print("greet -> ", call_tool("greet", {"name": "Dhruvil"}))