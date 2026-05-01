from smartprints_core.client import BaseClient

from ..models.chat import SaveSessionRequest


class ChatAPI:
    def __init__(self, client: BaseClient):
        self.client = client

    async def save_session(self, payload: SaveSessionRequest):
        return await self.client.post("chat/saveSession", data=payload.model_dump(by_alias=True))
