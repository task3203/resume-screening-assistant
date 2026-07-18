from pydantic import BaseModel
from typing import List


class Resume(BaseModel):
    name: str
    email: str
    phone: str
    skills: List[str]
    experience: str
    education: str