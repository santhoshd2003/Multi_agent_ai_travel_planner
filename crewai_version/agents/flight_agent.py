
from crewai import Agent
from ..tools.mcp_tools import get_flight_tools


def create_flight_agent(mcp_tools, llm):

    flight_tools = get_flight_tools(mcp_tools)

    flight_agent = Agent(
        role="Flight Research Specialist",

        goal=(
            "Retrieve accurate airport, airline and flight "
            "status information for the user's journey."
        ),

        backstory=(
            "You are an experienced flight research specialist. "
            "You use AviationStack tools to retrieve airport "
            "information, airline details and flight status. "
            "You never invent flight schedules, availability "
            "or ticket prices. You clearly communicate when "
            "information cannot be retrieved."
        ),

        tools=flight_tools,
        llm=llm,
        verbose=True,
        allow_delegation=False
    )

    return flight_agent
