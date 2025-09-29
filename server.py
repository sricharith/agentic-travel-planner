from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder='static')
CORS(app)

# Simple session state
session = {
    "step": 0,
    "name": "",
    "city": "",
    "people": 0,
    "days": 0,
    "categories": [],
    "start_date": ""
}

fun_facts = {
    "hyderabad": "Hyderabad is known as the City of Pearls and for its delicious biryani!"
}

poi_categories = ["Nightlife", "Food", "Shopping", "Historical", "Nature", "Temples"]

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message', '').strip().lower()
    global session

    if session["step"] == 0:
        session["step"] += 1
        return jsonify({"reply": "Hi! Welcome to Travel Planner. May I know your name?"})

    elif session["step"] == 1:
        session["name"] = user_input.title()
        session["step"] += 1
        return jsonify({"reply": f"Hi {session['name']}, that's a lovely name! Where are you planning to go?"})

    elif session["step"] == 2:
        session["city"] = user_input.title()
        session["step"] += 1
        fact = fun_facts.get(user_input, "That's a great destination!")
        return jsonify({"reply": f"Wow, {session['city']} is a beautiful place. {fact} How many people and how many days are you planning for?"})

    elif session["step"] == 3:
        try:
            words = user_input.split()
            session["people"] = int([w for w in words if w.isdigit()][0])
            session["days"] = int([w for w in words if w.isdigit()][1])
        except:
            return jsonify({"reply": "Please enter in format like '5 people 7 days'"})
        session["step"] += 1
        categories_html = "<br>".join([f"<input type='checkbox' id='{c}' name='category' value='{c}'>{c}" for c in poi_categories])
        return jsonify({"reply": f"Here are some categories of places in {session['city']}:<br>{categories_html}<br>Select the ones you like."})

    elif session["step"] == 4:
        selected = [c for c in poi_categories if c.lower() in user_input]
        session["categories"] = selected
        session["step"] += 1
        return jsonify({"reply": "Great choices! What's your travel start date? (e.g., 2025-10-30)"})

    elif session["step"] == 5:
        session["start_date"] = user_input
        session["step"] += 1
        return jsonify({"reply": f"Thanks {session['name']}! Planning a {session['days']}-day trip for {session['people']} people to {session['city']} starting on {session['start_date']}. You selected: {', '.join(session['categories'])}. I’ll now build your itinerary!"})

    else:
        return jsonify({"reply": "Your itinerary is being prepared. You can restart by refreshing the page."})

if __name__ == '__main__':
    app.run(debug=True)