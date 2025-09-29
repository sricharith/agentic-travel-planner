from langgraph.graph import StateGraph
from agents.input_handler import get_user_input
from agents.weather_agent import get_weather
from agents.poi_agent import get_pois
from agents.itinerary_agent import create_itinerary
from agents.replanner_agent import replan_day

def build_graph():
    graph = StateGraph()

    graph.add_node("input_handler", get_user_input)
    graph.add_node("weather_agent", get_weather)
    graph.add_node("poi_agent", get_pois)
    graph.add_node("itinerary_agent", create_itinerary)
    graph.add_node("replanner_agent", replan_day)

    graph.set_entry_point("input_handler")
    graph.add_edge("input_handler", "weather_agent")
    graph.add_edge("weather_agent", "poi_agent")
    graph.add_edge("poi_agent", "itinerary_agent")

    return graph.compile()