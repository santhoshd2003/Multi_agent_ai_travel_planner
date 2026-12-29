
from crewai import Task


def create_itinerary_task(
    source,
    destination,
    travel_date,
    duration
):

    return Task(

        description=f"""
        Prepare a complete travel itinerary.

        Departure: {source}
        Destination: {destination}
        Travel date: {travel_date}
        Duration: {duration} days.

        IMPORTANT DELEGATION CONTEXT:

        Before assigning this task to the Itinerary Agent,
        provide the relevant results from:

        1. Weather research.
        2. Flight research.
        3. Accommodation research.
        4. Budget analysis.

        The Itinerary Agent must use these results
        while preparing the travel plan.

        Instructions:

        1. Create a day-wise itinerary.
        2. Consider the available weather information.
        3. Consider flight information when planning
           arrival and departure arrangements.
        4. Incorporate accommodation recommendations.
        5. Keep the user's budget in mind.
        6. Suggest activities and sightseeing arrangements.
        7. Mention missing or unverified travel details.

        Do not invent confirmed flight bookings,
        hotel reservations or exact prices.

        Do not assume activities are open or available
        without verified information.
        """,

        expected_output="""
        A complete travel itinerary containing:

        - Trip overview
        - Day-wise activities
        - Weather considerations
        - Accommodation considerations
        - Transportation considerations
        - Budget considerations
        - Important travel precautions
        - Missing information and limitations
        """
    )
