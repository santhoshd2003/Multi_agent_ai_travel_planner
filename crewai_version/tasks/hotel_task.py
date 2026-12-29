
from crewai import Task


def create_hotel_task(destination, duration):

    return Task(

        description=f"""
        Prepare accommodation guidance for this trip.

        Destination: {destination}
        Duration: {duration} days.

        Instructions:

        1. Identify suitable areas to consider for accommodation.
        2. Explain suitable accommodation categories.
        3. Recommend useful hotel amenities.
        4. Consider the trip duration when suggesting
           accommodation arrangements.
        5. Mention what the traveler should verify
           before booking.

        No hotel search tool is available.

        Do not invent hotel names, live availability,
        ratings or prices.

        Clearly state that these are general accommodation
        recommendations, not verified hotel listings.
        """,

        expected_output="""
        An accommodation guidance report containing:

        - Destination
        - Recommended areas to consider
        - Accommodation categories
        - Useful amenities
        - Booking considerations
        - Information that requires verification
        """
    )
