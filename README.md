
---

```markdown
# 🌍 Agentic Travel Planner

An interactive AI‑powered travel planner built with **Flask (Python backend)** and a **simple HTML/JS frontend**.  
It collects user preferences (destination, dates, categories, etc.), fetches fun facts and weather, and generates a personalized itinerary.

---

## 🚀 Features

- Conversational chatbot interface  
- Dynamic fun facts (Wikipedia + Hugging Face LLM)  
- Real‑time weather integration (OpenWeatherMap API)  
- Category selection via checkboxes  
- Auto‑generated day‑by‑day itinerary  

---

## 📦 Requirements

- Python 3.9+  
- pip (Python package manager)  
- A Hugging Face API key (for fun facts)  
- An OpenWeatherMap API key (for weather data)  

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/sricharith04/agentic-travel-planner.git
cd agentic-travel-planner
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

If you don’t have a `requirements.txt` yet, create one with:
```txt
flask
flask-cors
requests
python-dotenv
huggingface-hub
```

### 4. Set up environment variables
Create a `.env` file in the project root:
```env
HUGGINGFACE_API_KEY=your_huggingface_key_here
OPENWEATHER_API_KEY=your_openweathermap_key_here
```

---

## ▶️ Running the Project

### 1. Start the Flask server
```bash
python server.py
```

By default, it runs on `http://localhost:5000`.

### 2. Open the frontend
Open your browser and go to:
```
http://localhost:5000/
```

You’ll see the chatbot interface. Start chatting to plan your trip!

---

## 🧪 Example Flow

1. Enter your name → `Sri`  
2. Enter destination → `Jaipur`  
3. Enter group size and days → `5 people 7 days`  
4. Select categories (Food, Historical, etc.)  
5. Enter start date → `2025-10-03`  
6. Receive a day‑by‑day itinerary with weather and fun facts 🎉

---

## 🔧 Troubleshooting

- **Raw HTML showing in chat** → Ensure backend doesn’t send `<input>` tags. Check `server.py` step 3.  
- **Itinerary not displaying** → Confirm `addMessage(data.reply, 'bot', true)` is used in `index.html`.  
- **Fun facts missing** → Verify `.env` has a valid Hugging Face key and internet access.  
- **Weather missing** → Verify `.env` has a valid OpenWeatherMap key.  

---

## 🔗 Repository

[https://github.com/sricharith/agentic-travel-planner](https://github.com/sricharith/agentic-travel-planner)
```

---