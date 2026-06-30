from typing import List, Dict, Any
from pydantic import BaseModel


class Skill(BaseModel):
    name: str
    confidence: float
    sources: List[str]


class Candidate(BaseModel):

    # ------------------------------------
    # Basic Information
    # ------------------------------------

    candidate_id: str

    full_name: str

    emails: List[str]

    phones: List[str]

    # ------------------------------------
    # Skills
    # ------------------------------------

    skills: List[Skill]

    # ------------------------------------
    # Other Details
    # ------------------------------------

    experience: str

    education: str

    github_repos: int

    # ------------------------------------
    # Confidence
    # ------------------------------------

    overall_confidence: float

    # ------------------------------------
    # Provenance
    # ------------------------------------

    provenance: List[Dict[str, Any]]