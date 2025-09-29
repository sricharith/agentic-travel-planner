def itinerary_prompt(city, dates, pois, weather):
    return f"""Plan a trip to {city} on {dates}.
POIs: {pois}
Weather: {weather}
Return a day-by-day itinerary."""