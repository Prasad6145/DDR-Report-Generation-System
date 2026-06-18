from pydantic import BaseModel
from typing import Optional


class Observation(BaseModel):

    area: str

    observation: str

    probable_issue: Optional[str] = None

    severity: Optional[str] = None

    recommendation: Optional[str] = None