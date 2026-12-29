
from crewai import Task


def create_weather_task(destination, duration):

    return Task(

        description=f"""
        Research weather conditions for the trip.

        Destination: {destination}
        Duration: {duration} days.

        Instructions:

        1. Retrieve current weather using get_current_weather.
        2. Retrieve the forecast using get_forecast.
        3. Analyze temperature, humidity and conditions.
        4. Identify weather-related travel concerns.
        5. Suggest appropriate clothing and precautions.

        Use actual tool results.

        Clearly mention if the forecast does not cover
        the entire trip.

        Do not invent weather alerts or conditions.
        """,

        expected_output="""
        A structured weather report containing:

        - Destination
        - Current weather
        - Available forecast
        - Weather-related concerns
        - Clothing recommendations
        - Travel precautions
        - Forecast limitations
        """
    )
