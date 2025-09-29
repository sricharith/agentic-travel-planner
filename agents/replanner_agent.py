def replan_day(itinerary, day_number, new_activity):
    itinerary[day_number - 1]["afternoon"] = new_activity
    return itinerary