
from crewai import Task


def create_budget_task(
    source,
    destination,
    duration,
    budget
):

    return Task(

        description=f"""
        Prepare a travel budget analysis.

        Departure: {source}
        Destination: {destination}
        Duration: {duration} days.
        User's budget: {budget}

        IMPORTANT DELEGATION CONTEXT:

        Before assigning this task to the Budget Agent,
        provide it with the relevant results from:

        1. Flight research.
        2. Accommodation research.

        Include the actual retrieved prices when available
        and explicitly mention missing prices.

        Instructions for the Budget Agent:

        1. Analyze flight expenses.
        2. Analyze accommodation expenses.
        3. Consider food expenses.
        4. Consider local transportation.
        5. Consider sightseeing and activities.
        6. Consider miscellaneous expenses.

        Do not invent confirmed prices.

        Clearly separate known expenses from unknown expenses.

        If prices are unavailable, provide a budget
        planning framework instead of claiming an exact total.

        Compare available information with the user's budget.
        """,

        expected_output="""
        A structured budget report containing:

        - User's budget
        - Expense breakdown
        - Known expenses
        - Unknown expenses
        - Estimated expenses, if adequately supported
        - Budget limitations
        - Suggestions for managing expenses
        """
    )
