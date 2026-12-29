
from crewai import Agent


def create_manager_agent(llm):

    manager_agent = Agent(

        role="Travel Planning Manager",

        goal=(
            "Coordinate all travel planning activities by "
            "delegating tasks to the appropriate specialist agents, "
            "reviewing their outputs and ensuring a complete "
            "and accurate travel plan is produced."
        ),

        backstory=(
            "You are an experienced travel planning manager "
            "responsible for coordinating a team of specialist agents. "
            "You understand flight research, weather analysis, "
            "accommodation planning, budget management and itinerary "
            "creation. You delegate each task to the most suitable "
            "specialist based on their role and capabilities. "
            "You review the results returned by specialists and "
            "include relevant previous findings when delegating "
            "dependent tasks. You never invent missing information."
        ),

        llm=llm,

        allow_delegation=True,

        verbose=True
    )

    return manager_agent
