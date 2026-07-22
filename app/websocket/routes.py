from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio

from websocket.manager import manager

router = APIRouter()


@router.websocket("/ws/live")
async def websocket_endpoint(websocket: WebSocket):

    await manager.connect(websocket)

    try:
        while True:
            try:
                await asyncio.wait_for(
                    websocket.receive_text(),
                    timeout=30
                )
            except asyncio.TimeoutError:
                # إبقاء الاتصال حيًا
                continue

    except WebSocketDisconnect:
        print(">>> WebSocket disconnected")

    finally:
        manager.disconnect(websocket)