from langchain_core.tools import Tool

def get_user_input(state):
    if not state.get("city"):
        return {"prompt": "Which city are you traveling to?"}
    if not state.get("dates"):
        return {"prompt": "What are your travel dates?"}
    return {"prompt": None}