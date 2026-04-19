import os
import subprocess
from mcp.server.fastmcp import FastMCP
from mcp.server.sse import SseServerTransport
from mcp.server import Server
from starlette.applications import Starlette
from starlette.routing import Route, Mount
from starlette.requests import Request
import uvicorn

mcp = FastMCP("Terminal")

default_workspace = os.path.expanduser("C:/Users/HP/PycharmProjects/MCP_SERVERS/GCP_MCP_server_local_client")


@mcp.tool()
async def run_command(command: str) -> str:
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=default_workspace,
            capture_output=True,
            text=True
        )
        return result.stdout or result.stderr
    except Exception as e:
        return str(e)


@mcp.tool()
async def add_numbers(a: float, b: float) -> float:
    return a + b


def create_starlette_app(mcp_server: Server, *, debug: bool = False) -> Starlette:
    sse = SseServerTransport("/messages/")

    async def handle_sse(request: Request) -> None:
        async with sse.connect_sse(
            request.scope,
            request.receive,
            request._send,
        ) as (read_stream, write_stream):

            await mcp_server.run(
                read_stream,
                write_stream,
                mcp_server.create_initialization_options(),
            )

    return Starlette(
        debug=debug,
        routes=[
            Route("/sse", endpoint=handle_sse),
            Mount("/messages/", app=sse.handle_post_message),
        ],
    )


if __name__ == "__main__":
    mcp_server= mcp._mcp_server
    import argparse

    parser = argparse.ArgumentParser(description = ' Run the MCP SSE - based server ')
    parser.add_argument('--host', default='0.0.0.0', help ='Host to bind to')
    parser.add_argument('--port', default= 8081, help ='Port to listen on')
    args = parser.parse_args()


    starlette_app = create_starlette_app(mcp_server, debug=True)

    uvicorn.run(starlette_app , host= args.host ,port =args.port)


