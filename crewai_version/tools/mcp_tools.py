
from contextlib import contextmanager

from crewai_tools import MCPServerAdapter


MCP_SERVERS = [
    {
        "url": "http://127.0.0.1:8001/mcp",
        "transport": "streamable-http",
    },
    {
        "url": "http://127.0.0.1:8002/mcp",
        "transport": "streamable-http",
    },
]


@contextmanager
def get_mcp_tools():

    print("Connecting to MCP servers...")

    with MCPServerAdapter(
        MCP_SERVERS,
        connect_timeout=60
    ) as tools:

        print("\nConnected successfully!")
        print("\nDiscovered MCP tools:")

        for tool in tools:
            print(f"- {tool.name}: {tool.description}")

        yield tools


def get_tools_by_names(mcp_tools, tool_names):

    selected_tools = [
        tool
        for tool in mcp_tools
        if tool.name in tool_names
    ]

    missing_tools = set(tool_names) - {
        tool.name for tool in selected_tools
    }

    if missing_tools:
        raise ValueError(
            f"MCP tools not discovered: {sorted(missing_tools)}"
        )

    return selected_tools


def get_weather_tools(mcp_tools):

    return get_tools_by_names(
        mcp_tools,
        [
            "get_current_weather",
            "get_forecast",
        ]
    )


def get_flight_tools(mcp_tools):

    return get_tools_by_names(
        mcp_tools,
        [
            "list_airports",
            "list_airlines",
            "get_flight_status",
        ]
    )
