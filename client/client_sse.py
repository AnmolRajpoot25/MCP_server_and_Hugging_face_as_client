import asyncio
import os
import sys
import json
from typing import Optional

from mcp import ClientSession
from mcp.client.sse import sse_client

import requests  # ✅ NEW (for Hugging Face)

from dotenv import load_dotenv
load_dotenv()


class MCPClient:
    def __init__(self):
        self.session: Optional[ClientSession] = None
        self._streams_context = None
        self._session_context = None

        # ✅ Hugging Face API
        self.hf_api_key = os.getenv("HF_API_KEY")
        if not self.hf_api_key:
            raise ValueError("HF_API_KEY not found in .env")

        self.headers = {
            "Authorization": f"Bearer {self.hf_api_key}"
        }

        # You can change model if needed
        self.model_url = "https://api-inference.huggingface.co/models/google/flan-t5-large"

    # ---------------- SSE CONNECTION ----------------
    async def connect_to_sse_server(self, server_url: str):
        self._streams_context = sse_client(url=server_url)
        streams = await self._streams_context.__aenter__()

        self._session_context = ClientSession(*streams)
        self.session: ClientSession = await self._session_context.__aenter__()

        await self.session.initialize()

        response = await self.session.list_tools()
        tools = response.tools
        print("\nConnected tools:", [tool.name for tool in tools])

    # ---------------- CLEANUP ----------------
    async def cleanup(self):
        if self._session_context:
            await self._session_context.__aexit__(None, None, None)
        if self._streams_context:
            await self._streams_context.__aexit__(None, None, None)

    # ---------------- HF CALL ----------------
    def query_huggingface(self, prompt: str) -> str:
        payload = {"inputs": prompt}

        response = requests.post(
            self.model_url,
            headers=self.headers,
            json=payload
        )

        if response.status_code != 200:
            return f"HF Error: {response.text}"

        result = response.json()

        try:
            return result[0]["generated_text"]
        except:
            return str(result)

    # ---------------- PROCESS QUERY ----------------
    async def process_query(self, query: str) -> str:

        # 🔹 Simple rule-based tool calling (minimal change)
        if query.startswith("add"):
            # Example: add 2 3
            _, a, b = query.split()
            result = await self.session.call_tool(
                "add_numbers",
                {"a": float(a), "b": float(b)}
            )
            return f"Tool Result: {result.content}"

        elif query.startswith("cmd"):
            # Example: cmd dir
            command = query.replace("cmd ", "")
            result = await self.session.call_tool(
                "run_command",
                {"command": command}
            )
            return f"Command Output:\n{result.content}"

        # 🔹 Otherwise → Hugging Face
        return self.query_huggingface(query)

    # ---------------- CHAT LOOP ----------------
    async def chat_loop(self):
        print("\nMCP Client Started (HF mode)! Type 'quit' to exit.")

        while True:
            query = input("\nQuery: ").strip()
            if query.lower() == 'quit':
                break

            response = await self.process_query(query)
            print("\n" + response)


# ---------------- MAIN ----------------
async def main():
    server_url = "http://localhost:8081/sse"   # 👈 hardcoded

    client = MCPClient()
    try:
        await client.connect_to_sse_server(server_url)
        await client.chat_loop()
    finally:
        await client.cleanup()


if __name__ == "__main__":
    asyncio.run(main())