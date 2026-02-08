from pydantic import BaseModel
from typing import Optional

class CVE(BaseModel):
    id: str
    sourceIdentifier : Optional[str] = None
    published : Optional[str] = None
    lastModified : Optional[str] = None