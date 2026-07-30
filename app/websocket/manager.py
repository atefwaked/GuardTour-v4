import asyncio
import json
from typing import List

from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.loop = None

    async def connect(self, websocket: WebSocket):
        await websocket.accept()

        if self.loop is None:
            self.loop = asyncio.get_running_loop()
            print(">>> WebSocket event loop initialized")

        self.active_connections.append(websocket)
        print(f">>> Client connected. Total = {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
            print(f">>> Client disconnected. Total = {len(self.active_connections)}")

    async def broadcast(self, message: dict):
        print(f">>> Broadcasting to {len(self.active_connections)} clients")
        print(f">>> Message: {message}")

        dead = []

        for connection in self.active_connections:
            try:
                print(">>> Before send")
                await connection.send_json(message)
                print(">>> After send")
            except Exception as e:
                print(f">>> Send failed: {repr(e)}")
                dead.append(connection)

        for connection in dead:
            self.disconnect(connection)


manager = ConnectionManager()
