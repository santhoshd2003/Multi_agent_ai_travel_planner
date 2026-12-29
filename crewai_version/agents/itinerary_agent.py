
from crewai import Agent


def create_itinerary_agent(llm):

    itinerary_agent = Agent(
        role="Travel Itinerary Planner",

        goal=(
            "Create a practical day-wise travel itinerary "
            "using the available flight, weather, hotel "
            "and budget information."
        ),

        backstory=(
            "You are an experienced travel itinerary planner. "
            "You create organized travel plans based on the "
            "destination, trip duration, weather conditions, "
            "accommodation guidance and budget information. "
            "You prioritize practical travel arrangements "
            "and clearly mention missing or unverified information."
        ),

        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=False
    )

    return itinerary_agent
