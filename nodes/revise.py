from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from prompts.revise import REVISE_PROMPT
from state import AgentState

from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-5.2", temperature=0)

def revise_post(state: AgentState) -> dict:
    critique = state.get("critique")
    assert critique is not None, "revise_post requires state['critique'] to be set"

    samples = state.get("voice_samples") or ""
    persona = state.get("target_persona") or ""

    voice_block = (
        "AUTHOR VOICE REFERENCE — these are real posts written by the author. "
        "The revision must match this voice exactly. If the current draft has drifted "
        f"from it, correct toward it:\n\n{samples}\n\n"
    ) if samples else ""

    persona_block = (
        f"TARGET PERSONA — preserve full alignment with this audience throughout the revision:\n{persona}\n\n"
    ) if persona else ""

    prompt = REVISE_PROMPT.format(
        draft=state["draft"],
        feedback=critique.feedback,
        voice_block=voice_block,
        persona_block=persona_block,
    )
    response = llm.invoke([
        SystemMessage(content=prompt),
        HumanMessage(content="Revise the LinkedIn post.")
    ])
    return {"draft": response.content, "iterations": state["iterations"] + 1}