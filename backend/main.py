"""
Career Guidance — FastAPI Backend
Routes, matching logic, and resume upload endpoint.
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List

from data import ROLES_DB, SKILL_NORMALIZE, DOMAIN_COMPANIES
from models import (
    UserProfile, MatchResult, MatchResponse,
    ResumeResponse, RoleSummary,
    CompanyInfo, RoadmapPhase, CourseInfo, MissingSkills
)

app = FastAPI(
    title="Career Guidance Engine",
    description="AI-powered career recommendation API for Indian tech professionals",
    version="1.0.0"
)

# CORS — allow the frontend to call this API from localhost
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─────────────────────────────────────────────────────────────
# MATCHING ALGORITHM
# ─────────────────────────────────────────────────────────────

def normalize_skill(skill: str) -> str:
    """Normalize a skill string to its canonical form."""
    lowered = skill.strip().lower()
    return SKILL_NORMALIZE.get(lowered, skill.strip())


def compute_match(user_skills: List[str], role_data: dict) -> dict:
    """
    Calculate match score between user skills and a role.
    
    Formula:
        core_match = matched_core / total_core * 70
        extra_match = matched_extra / total_extra * 30
        score = core_match + extra_match
    
    Core skills are weighted 70%, extra skills 30%.
    """
    user_set = set(s.lower() for s in user_skills)
    
    core_skills = role_data["core_skills"]
    extra_skills = role_data["extra_skills"]
    
    core_set = set(s.lower() for s in core_skills)
    extra_set = set(s.lower() for s in extra_skills)
    
    core_matched = user_set.intersection(core_set)
    extra_matched = user_set.intersection(extra_set)
    
    # Weighted scoring: core = 70%, extra = 30%
    core_score = (len(core_matched) / len(core_set) * 70) if core_set else 0
    extra_score = (len(extra_matched) / len(extra_set) * 30) if extra_set else 0
    
    total_score = int(min(core_score + extra_score, 100))
    
    # Missing skills
    missing_core = [s for s in core_skills if s.lower() not in user_set]
    missing_extra = [s for s in extra_skills if s.lower() not in user_set]
    
    return {
        "score": total_score,
        "missing_core": missing_core,
        "missing_extra": missing_extra,
    }


# ─────────────────────────────────────────────────────────────
# ENDPOINTS
# ─────────────────────────────────────────────────────────────

@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "service": "Career Guidance Engine",
        "status": "running",
        "version": "1.0.0",
        "total_roles": len(ROLES_DB)
    }


@app.post("/api/match", response_model=MatchResponse)
async def get_career_matches(profile: UserProfile):
    """
    Calculate role matches based on user skills.
    
    Accepts a user profile with skills list and returns
    sorted career matches with scores, salary predictions,
    missing skills, companies, roadmaps, and courses.
    """
    # Normalize user skills
    normalized_skills = [normalize_skill(s) for s in profile.skills]
    
    matches = []
    
    for role_id, role_data in ROLES_DB.items():
        result = compute_match(normalized_skills, role_data)
        score = result["score"]
        
        # Interest alignment bonus: +10% if user's domain interest matches
        if profile.interested_domains:
            domain_lower = role_data["domain"].lower()
            for interest in profile.interested_domains:
                if interest.lower() in domain_lower or domain_lower in interest.lower():
                    score = min(score + 10, 100)
                    break
        
        # Only return roles with >15% match
        if score > 15:
            match = MatchResult(
                role_id=role_id,
                role=role_data["name"],
                domain=role_data["domain"],
                match_score=score,
                predicted_salary=role_data["package"],
                description=role_data["description"],
                missing_skills=MissingSkills(
                    core=result["missing_core"],
                    extra=result["missing_extra"]
                ),
                companies=[CompanyInfo(**c) for c in role_data["companies"]],
                roadmap=[RoadmapPhase(**r) for r in role_data["roadmap"]],
                courses=[CourseInfo(**c) for c in role_data["courses"]]
            )
            matches.append(match)
    
    # Sort by highest match score
    matches.sort(key=lambda m: m.match_score, reverse=True)
    
    return MatchResponse(
        status="success",
        total_matches=len(matches),
        matches=matches
    )


@app.post("/api/upload-resume", response_model=ResumeResponse)
async def upload_resume(file: UploadFile = File(...)):
    """
    Mock endpoint for resume PDF parsing.
    
    In production, this would use PyPDF2 or pdfplumber to extract text,
    then NLP keyword extraction to identify skills.
    Currently returns mock extracted skills for demonstration.
    """
    # Validate file type
    allowed_types = [
        "application/pdf",
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ]
    
    if file.content_type not in allowed_types:
        # Try filename extension as fallback
        if not file.filename.lower().endswith(('.pdf', '.doc', '.docx')):
            raise HTTPException(
                status_code=400,
                detail="Unsupported file type. Please upload PDF, DOC, or DOCX."
            )
    
    # Read file content (mock parsing — scan for keywords)
    content = await file.read()
    text = ""
    try:
        text = content.decode("utf-8", errors="ignore").lower()
    except Exception:
        text = ""
    
    # Extract skills by scanning for known keywords
    found_skills = set()
    for keyword, canonical in SKILL_NORMALIZE.items():
        if keyword in text:
            found_skills.add(canonical)
    
    # Fallback if no skills detected
    if not found_skills:
        found_skills = {"Python", "SQL", "Pandas", "Statistics", "NumPy"}
    
    return ResumeResponse(
        filename=file.filename,
        message=f"Resume parsed successfully. Extracted {len(found_skills)} skill tags.",
        extracted_skills=sorted(list(found_skills))
    )


@app.get("/api/roles", response_model=List[RoleSummary])
async def list_all_roles():
    """Return a summary list of all available career roles."""
    roles = []
    for role_id, data in ROLES_DB.items():
        roles.append(RoleSummary(
            role_id=role_id,
            name=data["name"],
            domain=data["domain"],
            package=data["package"],
            core_skills=data["core_skills"]
        ))
    return roles


@app.get("/api/roles/{role_id}")
async def get_role_details(role_id: str):
    """Return full details for a specific role."""
    if role_id not in ROLES_DB:
        raise HTTPException(status_code=404, detail=f"Role '{role_id}' not found.")
    
    data = ROLES_DB[role_id]
    return {
        "role_id": role_id,
        **data
    }


@app.get("/api/domains")
async def list_domains():
    """Return domain → companies mapping."""
    return DOMAIN_COMPANIES


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
