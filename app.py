import os
import json
from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# ---- NEW Gemini API Setup ----
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

# ---- Load FAQ data ----
def load_faq():
    try:
        with open('faq_data.json', 'r') as file:
            return json.load(file)
    except:
        return {"questions": []}

def search_faq(user_question):
    faq = load_faq()
    q = user_question.lower().strip()
    for item in faq["questions"]:
        if item["pattern"] in q:
            return item["answer"]
    return None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get("message")
    print(f"[DEBUG] User: {user_message}")

    # 1. Local FAQ
    local_answer = search_faq(user_message)
    if local_answer:
        return jsonify({"response": local_answer, "source": "local"})

    # 2. Gemini AI (New Library Style)
    try:
        # Using the new client style
        # Using the new model found in your list
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_message
        )
        return jsonify({"response": response.text, "source": "gemini"})
    except Exception as e:
        print(f"\n[ERROR] AI Failed: {e}")
        return jsonify({"response": "Sorry, my AI brain is having trouble. Check terminal for error."})

if __name__ == '__main__':
    print("\n[STARTUP] Testing AI Connection with gemini-2.5-flash...")
    try:
        # Testing with the new model name
        test = client.models.generate_content(model='gemini-2.5-flash', contents="Hi")
        print(f"[STARTUP] AI Status: Working! ({test.text[:10]}...)\n")
    except Exception as e:
        print(f"[STARTUP] AI Status: FAILED!")
        print(f"Error: {e}\n")

    app.run(debug=True)
