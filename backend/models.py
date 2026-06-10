"""
Career Guidance — Pydantic Models
Request/Response schemas for the FastAPI endpoints.
"""

from pydantic import BaseModel
from typing import List, Optional


class UserProfile(BaseModel):
    """User profile submitted for career matching."""
    name: str
    city: str
    degree: str
    skills: List[str]
    interested_domains: List[str] = []


class CompanyInfo(BaseModel):
    """Company hiring details."""
    name: str
    salary: str
    details: str


class RoadmapPhase(BaseModel):
    """A single phase in the career roadmap."""
    phase: str
    description: str


class CourseInfo(BaseModel):
    """Recommended course resource."""
    name: str
    link: str


class MissingSkills(BaseModel):
    """Skills the user is missing for a role."""
    core: List[str]
    extra: List[str]


class MatchResult(BaseModel):
    """A single career match result."""
    role_id: str
    role: str
    domain: str
    match_score: int
    predicted_salary: str
    description: str
    missing_skills: MissingSkills
    companies: List[CompanyInfo]
    roadmap: List[RoadmapPhase]
    courses: List[CourseInfo]


class MatchResponse(BaseModel):
    """Response from the /api/match endpoint."""
    status: str
    total_matches: int
    matches: List[MatchResult]


class ResumeResponse(BaseModel):
    """Response from the /api/upload-resume endpoint."""
    filename: str
    message: str
    extracted_skills: List[str]


class RoleSummary(BaseModel):
    """Brief role info for the roles listing endpoint."""
    role_id: str
    name: str
    domain: str
    package: str
    core_skills: List[str]
