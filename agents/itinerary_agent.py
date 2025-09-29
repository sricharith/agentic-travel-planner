def create_itinerary(pois, weather, dates):
    itinerary = []
    for i, date in enumerate(dates):
        day_plan = {
            "day": i + 1,
            "date": date,
            "morning": pois[i % len(pois)]["name"],
            "afternoon": pois[(i + 1) % len(pois)]["name"],
            "evening": "Free exploration",
            "weather": weather[i]["weather"]
        }
        itinerary.append(day_plan)
    return itinerary