from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from schemas.critique import PostCritique
from prompts.critique import CRITIQUE_PROMPT
from state import AgentState

load_dotenv()

llm = ChatOpenAI(model="gpt-5.2", temperature=0)
structured_llm = llm.with_structured_output(PostCritique)


def critique_post(state: AgentState) -> dict:
    persona = state.get("target_persona") or ""

    persona_block = (
        f"TARGET PERSONA — this post is written to attract:\n{persona}\n\n"
        "Score relevance_score strictly against this persona. A post targeting an ML Engineer "
        "at a Series B will be penalised for missing signals that audience looks for, even if "
        "it would satisfy a generic tech recruiter.\n\n"
    ) if persona else ""

    prompt = CRITIQUE_PROMPT.format(draft=state["draft"], persona_block=persona_block)
    result = structured_llm.invoke([
        SystemMessage(content=prompt),
        HumanMessage(content="Score and critique this post."),
    ])
    return {"critique": result}
