from typing import List

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

class HumanMessage(SmartprintsBaseModel):
    content: str
    datetime: str
    audio: bool = False

class AIMessage(SmartprintsBaseModel):
    content: str
    latency: float

class ConversationInstance(SmartprintsBaseModel):
    human: HumanMessage
    ai: AIMessage

class SaveSessionRequest(SmartprintsBaseModel):
    phone: str
    date: str
    total_token_input: str = Field("", alias="totalTokenInput")
    total_token_output: str = Field("", alias="totalTokenOutput")
    application_name: str = Field(..., alias="applicationName")
    duration: str = ""
    conversation: List[ConversationInstance]
