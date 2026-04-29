from smartprints_core.client import BaseClient

class ChatAPI:
    def __init__(self, client: BaseClient):
        self.client = client

    async def save_session(self, payload: dict):
        return await self.client.post("chat/saveSession", data=payload)
