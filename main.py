from langchain_core.messages import HumanMessage
from graph.workflow import research_workflow
from token_tracker import tracker


def main():

    tracker.reset()

    query = input("\nWhat would you like to research? ")

    print("\nStarting Multi-Agent Research System...")
    print("=" * 50)

    try:

        result = research_workflow.invoke(
            {
                "messages": [HumanMessage(content=query)]
            }
        )

        print("\n" + "=" * 50)
        print("          FINAL RESEARCH REPORT")
        print("=" * 50 + "\n")

        print(result.get("draft", "No report generated."))

        print("\n" + "=" * 50)
        print("              REVIEW SUMMARY")
        print("=" * 50)

        print("Review Status:", result.get("review_status", "Unavailable"))

        if result.get("feedback"):
            print("Reviewer Feedback:", result["feedback"])

        print("\nResearch pipeline completed!")

    finally:

        tracker.summary()


if __name__ == "__main__":
    main()