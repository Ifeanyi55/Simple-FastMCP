# from prefab_ui.app import PrefabApp
# from prefab_ui.components import Column, Heading, Text, Badge, Row
# from fastmcp import FastMCP

# mcp = FastMCP("Dev MCP Server")

# @mcp.tool(app=True)
# def greet(name:str) -> PrefabApp:
#     """Greet someone with a visual card"""
#     with Column(gap=4, css_class="p-6") as view:
#         Heading(f"Hello, {name}!")
#         with Row(gap=2, align="center"):
#             Text("Status")
#             Badge("Greeted", variant="success")

#     return PrefabApp(view=view)

# if __name__ == "__main__":
#     mcp.run(transport="http", port=8000)

from prefab_ui.app import PrefabApp
from prefab_ui.components import Column, Heading
from prefab_ui.components.charts import BarChart, ChartSeries
from fastmcp import FastMCP

mcp = FastMCP("Dashboard")


@mcp.tool(app=True)
def revenue_chart(year: int) -> PrefabApp:
    """Show annual revenue as an interactive bar chart."""
    data = [
        {"quarter": "Q1", "revenue": 42000},
        {"quarter": "Q2", "revenue": 51000},
        {"quarter": "Q3", "revenue": 47000},
        {"quarter": "Q4", "revenue": 63000},
    ]

    with Column(gap=4, css_class="p-6") as view:
        Heading(f"{year} Revenue")
        BarChart(
            data=data,
            series=[ChartSeries(data_key="revenue", label="Revenue")],
            x_axis="quarter",
        )

    return PrefabApp(view=view)