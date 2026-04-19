from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/check', methods=['POST'])
def check():
    data = request.json
    symptoms = data.get("symptoms", "").strip()

    if not symptoms:
        return jsonify({"result": "Please enter your symptoms."})

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful medical information assistant. "
                        "When a user describes symptoms, provide: "
                        "1) A brief overview, "
                        "2) 2-3 possible conditions, "
                        "3) Recommended next steps. "
                        "Be concise and clear. Do NOT diagnose. Use plain text, no markdown symbols."
                    )
                },
                {
                    "role": "user",
                    "content": f"Symptoms: {symptoms}"
                }
            ]
        )
        result = response.choices[0].message.content

    except Exception as e:
        result = f"Error: {str(e)}"

    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(debug=True)