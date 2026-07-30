import asyncio

from websocket.manager import manager


class LiveEventService:

    @staticmethod
    def _send(event: str, data: dict):
        print(f">>> SEND EVENT: {event}")
        print(f">>> Manager loop = {manager.loop}")

        if manager.loop is None:
            print(">>> WebSocket loop not initialized")
            return

        future = asyncio.run_coroutine_threadsafe(
            manager.broadcast(
                {
                    "event": event,
                    "data": data,
                }
            ),
            manager.loop,
        )

        try:
            future.result(timeout=5)
        except Exception as e:
            print(f">>> Broadcast failed: {e}")

    @classmethod
    def patrol_started(cls, patrol):
        cls._send(
            "patrol_started",
            {
                "patrol_run_id": patrol.id,
                "guard_id": patrol.guard_id,
            },
        )

    @classmethod
    def patrol_completed(cls, patrol):
        print(">>> PATROL COMPLETED EVENT")

        cls._send(
            "patrol_completed",
            {
                "patrol_run_id": patrol.id,
            },
        )

    @classmethod
    def checkpoint_scanned(cls, log):
        print(">>> CHECKPOINT SCANNED EVENT")

        cls._send(
            "checkpoint_scanned",
            {
                "patrol_run_id": log.patrol_run_id,
                "checkpoint_id": log.checkpoint_id,
                "sequence": log.sequence_no,
            },
        )

    @classmethod
    def gps_updated(cls, device):
        cls._send(
            "gps_updated",
            {
                "device_id": device.id,
                "latitude": device.latitude,
                "longitude": device.longitude,
                "battery": device.battery,
                "online": device.is_online,
            },
        )

    @classmethod
    def alert_created(cls, alert):
        cls._send(
            "alert_created",
            {
                "alert_id": alert.id,
                "title": alert.title,
                "severity": alert.severity,
            },
        )
