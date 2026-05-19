from dotenv import load_dotenv

load_dotenv()

from graph import graph

def main():
    topic = input("Enter your topic or experience: ").strip()

    result = graph.invoke(
        {
            "topic": topic,
            "draft": "",
            "critique": None,
            "iterations": 0,
            "search_results": None,
            "final_post": None,
        }
    )

    critique = result["critique"]

    print(f"\n--- Completed in {result['iterations']} revision(s) ---")
    print(f"Scores — Hook: {critique.hook_score} | Relevance: {critique.relevance_score} | Authenticity: {critique.authenticity_score} | CTA: {critique.cta_score} | Overall: {critique.overall_score}")
    print(f"\n--- Final Post ---\n{result['draft']}")


if __name__ == "__main__":
    main()