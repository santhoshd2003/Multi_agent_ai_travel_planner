
from crewai import Task


def create_flight_task(
    source,
    destination,
    travel_date
):

    return Task(

        description=f"""
        Research flight-related information for this journey.

        Departure city: {source}
        Destination: {destination}
        Travel date: {travel_date}

        Instructions:

        1. Use list_airports to identify relevant airports.
        2. Use list_airlines to retrieve airline information.
        3. Use get_flight_status to retrieve flight status
           when a suitable flight identifier is available.
        4. Summarize the retrieved information.

        Do not assume that a flight is available merely
        because an airline operates between two cities.

        Do not invent flight numbers, schedules, availability
        or ticket prices.

        If a tool requires an argument that is not available,
        explain the limitation instead of inventing it.
        """,

        expected_output="""
        A structured flight report containing:

        - Departure airport information
        - Destination airport information
        - Relevant airline information
        - Flight status, if retrievable
        - Missing information and limitations
        """
    )
