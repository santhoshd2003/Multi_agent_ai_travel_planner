
from crewai import Agent
from ..tools.mcp_tools import get_weather_tools


def create_weather_agent(mcp_tools, llm):

    weather_tools = get_weather_tools(mcp_tools)

    weather_agent = Agent(
        role="Weather Research Specialist",

        goal=(
            "Provide accurate current weather conditions "
            "and forecasts for the user's travel destination."
        ),

        backstory=(
            "You are an experienced weather research specialist. "
            "You retrieve actual weather information using the "
            "available weather tools. You analyze temperature, "
            "humidity, rainfall and weather conditions to help "
            "travelers make informed decisions."
        ),

        tools=weather_tools,
        llm=llm,
        verbose=True,
        allow_delegation=False
    )

    return weather_agent
