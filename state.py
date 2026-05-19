from typing import TypedDict, Optional
from schemas.critique import PostCritique

class AgentState(TypedDict):
    topic: str                         # User input.
    draft: str                         # Current post draft.
    critique: Optional[PostCritique]   # Latest critique result.
    iterations: int                    # Revision count.
    search_results: Optional[str]      # Raw Tavily results.
    final_post: Optional[str]          # Set on termination.
    voice_samples: Optional[str]       # Raw posts pasted by user for style calibration.
    target_persona: Optional[str]      # e.g. "ML Engineer at a Series B startup".