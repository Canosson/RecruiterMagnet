from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from prompts.generate import GENERATE_PROMPT
from state import AgentState
from tools.web_search import search_web

from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model="gpt-5.2", temperature=0)

def genearte_post(state: AgentState) -> dict:
    search_results = search_web(state["topic"])

    samples = state.get("voice_samples") or ""
    persona = state.get("target_persona") or ""

    voice_block = (
        "VOICE SAMPLES — these are real posts written by the author. Match their "
        "sentence length, vocabulary range, formality level, and rhythm exactly. "
        "Do not summarise or extract rules — read the samples directly and let them "
        f"calibrate your output:\n\n{samples}\n\n"
    ) if samples else ""

    persona_block = (
        f"TARGET PERSONA — write to attract this specific recruiter or hiring manager profile:\n{persona}\n\n"
        "Every technical claim, framing choice, and CTA should signal relevance to this persona specifically.\n\n"
    ) if persona else ""

    prompt = GENERATE_PROMPT.format(
        topic=state["topic"],
        search_results=search_results,
        voice_block=voice_block,
        persona_block=persona_block,
    )
    response = llm.invoke(
        [
            SystemMessage(content=prompt),
            HumanMessage(content="Write the LinkedIn post."),
        ]
    )
    return {"search_results": search_results, "draft": response.content}