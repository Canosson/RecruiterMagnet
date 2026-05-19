from pydantic import BaseModel

class PostCritique(BaseModel):
    hook_score: int            # score (1-10) - Opening line stops the scroll-
    relevance_score: int       # score (1-10) - Relevant to tech/recruiter audience.
    authenticity_score: int    # score (1-10) - Sounds human, not AI-generated.
    cta_score: int             # score (1-10) - Clear call to action.
    overall_score: int         # score (1-10) - Weighted composite.
    feedback: str              # Specific, actionable revision notes.
    should_continue: bool      # True if revision needed.