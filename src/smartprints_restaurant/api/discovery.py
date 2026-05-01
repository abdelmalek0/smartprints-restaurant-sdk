from typing import Any
from typing import Dict
from typing import List

from smartprints_core.client import BaseClient

from ..models.branch import Branch
from ..models.branch import BranchMinimal
from ..models.client import Client
from ..models.config import Config
from ..models.kiosk import Kiosk
from ..models.payment import PaymentMethod

class DiscoveryAPI:
    def __init__(self, client: BaseClient):
        self.client = client

    async def fetch_client_info(self, client_id: int) -> Client:
        return await self.client.get(f"client/{client_id}", response_model=Client)

    async def fetch_branches(self, client_id: int, branch_id: int) -> List[BranchMinimal]:
        data = await self.client.get(
            f"branch/search/findAllBranchNames?idCLIENT={client_id}&idBRANCH={branch_id}"
        )
        return [BranchMinimal.model_validate(item) for item in data]

    async def fetch_client_branches(self, client_id: int) -> List[Branch]:
        data = await self.client.get(f"client/{client_id}/branches")
        return [Branch.model_validate(b) for b in data.get("_embedded", {}).get("branch", [])]

    async def fetch_branch_kiosks(self, branch_id: int) -> List[Kiosk]:
        data = await self.client.get(f"branch/{branch_id}/kiosks")
        return [Kiosk.model_validate(k) for k in data.get("_embedded", {}).get("kiosk", [])]

    async def fetch_payment_methods(self, client_id: int) -> List[PaymentMethod]:
        data = await self.client.get(f"client/{client_id}/paymentMethods")
        return [PaymentMethod.model_validate(p) for p in data.get("_embedded", {}).get("paymentMethod", [])]

    async def fetch_config(self) -> List[Config]:
        data = await self.client.get("config")
        return [Config.model_validate(c) for c in data.get("_embedded", {}).get("config", [])]
        
    async def fetch_distinct_sources(self, client_id: int) -> str:
        """Returns the raw comma-separated sources string."""
        return (await self.client.get("order/search/getDistinctSources", params={"idCLIENT": client_id}))

    async def fetch_branch(self, branch_id: int) -> Branch:
        return await self.client.get(f"branch/{branch_id}", response_model=Branch)
