from graph.travel_graph import build_graph

def run():
    state = {"city": "New Delhi", "dates": ["2025-09-24", "2025-09-25"]}
    graph = build_graph()
    result = graph.invoke(state)
    print("Final Itinerary:")
    for day in result:
        print(day)

if __name__ == "__main__":
    run()