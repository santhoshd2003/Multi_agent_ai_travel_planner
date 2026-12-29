
import os

from dotenv import load_dotenv
from crewai import LLM

from .tools.mcp_tools import get_mcp_tools
from .crew import create_travel_crew


load_dotenv()


def main():

    # ----------------------------------
    # 1. Configure LLM
    # ----------------------------------

    llm = LLM(
        model="openai/openai/gpt-oss-120b",
        api_key=os.getenv("GROQ_API_KEY"),
        base_url="https://api.groq.com/openai/v1",
        temperature=0.2
    )


    # ----------------------------------
    # 2. Get User Input
    # ----------------------------------

    source = input("Enter departure city: ")

    destination = input("Enter destination: ")

    travel_date = input("Enter travel date: ")

    duration = int(
        input("Enter trip duration in days: ")
    )

    budget = input("Enter your total travel budget: ")


    # ----------------------------------
    # 3. Connect MCP Servers
    # ----------------------------------

    with get_mcp_tools() as mcp_tools:

        # ----------------------------------
        # 4. Create Travel Crew
        # ----------------------------------

        travel_crew = create_travel_crew(

            mcp_tools=mcp_tools,

            llm=llm,

            source=source,

            destination=destination,

            travel_date=travel_date,

            duration=duration,

            budget=budget
        )


        # ----------------------------------
        # 5. Execute Crew
        # ----------------------------------

        result = travel_crew.kickoff()


        # ----------------------------------
        # 6. Display Final Result
        # ----------------------------------

        print("\n========== COMPLETE TRAVEL PLAN ==========")

        print(result)


if __name__ == "__main__":
    main()
