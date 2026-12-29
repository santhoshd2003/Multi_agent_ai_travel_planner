
from crewai import Crew, Process

from .agents.manager_agent import create_manager_agent

from .agents.weather_agent import create_weather_agent
from .agents.flight_agent import create_flight_agent
from .agents.hotel_agent import create_hotel_agent
from .agents.budget_agent import create_budget_agent
from .agents.itinerary_agent import create_itinerary_agent

from .tasks.weather_task import create_weather_task
from .tasks.flight_task import create_flight_task
from .tasks.hotel_task import create_hotel_task
from .tasks.budget_task import create_budget_task
from .tasks.itinerary_task import create_itinerary_task


def create_travel_crew(
    mcp_tools,
    llm,
    source,
    destination,
    travel_date,
    duration,
    budget
):

    # ----------------------------------
    # 1. Create Manager Agent
    # ----------------------------------

    manager_agent = create_manager_agent(llm)


    # ----------------------------------
    # 2. Create Specialist Agents
    # ----------------------------------

    weather_agent = create_weather_agent(
        mcp_tools,
        llm
    )

    flight_agent = create_flight_agent(
        mcp_tools,
        llm
    )

    hotel_agent = create_hotel_agent(llm)

    budget_agent = create_budget_agent(llm)

    itinerary_agent = create_itinerary_agent(llm)


    # ----------------------------------
    # 3. Create Tasks
    # ----------------------------------

    weather_task = create_weather_task(
        destination,
        duration
    )

    flight_task = create_flight_task(
        source,
        destination,
        travel_date
    )

    hotel_task = create_hotel_task(
        destination,
        duration
    )

    budget_task = create_budget_task(
        source,
        destination,
        duration,
        budget
    )

    itinerary_task = create_itinerary_task(
        source,
        destination,
        travel_date,
        duration
    )


    # ----------------------------------
    # 4. Create Hierarchical Crew
    # ----------------------------------

    travel_crew = Crew(

        agents=[
            weather_agent,
            flight_agent,
            hotel_agent,
            budget_agent,
            itinerary_agent
        ],

        tasks=[
            weather_task,
            flight_task,
            hotel_task,
            budget_task,
            itinerary_task
        ],

        process=Process.hierarchical,

        manager_agent=manager_agent,

        verbose=True
    )

    return travel_crew
