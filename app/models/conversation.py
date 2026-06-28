from datetime import datetime
from pydantic import BaseModel, Field


class ConversationTurn(BaseModel):

    role: str           # user / assistant

    message: str

    timestamp: datetime = Field(
        default_factory=datetime.utcnow
    )
