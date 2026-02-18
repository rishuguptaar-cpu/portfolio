from flask import Flask, render_template, request, jsonify
from groq import Groq
import os

from dotenv import load_dotenv

load_dotenv()

# Initialize Groq client
# NOTE: In production, use environment variables for API keys
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)

# Load PDF context
try:
    from pypdf import PdfReader
    reader = PdfReader("Document.pdf")
    PDF_CONTEXT = ""
    for page in reader.pages:
        try:
             PDF_CONTEXT += page.extract_text(extraction_mode="layout") + "\n"
        except:
             PDF_CONTEXT += page.extract_text() + "\n"
except Exception as e:
    print(f"Error loading PDF: {e}")
    PDF_CONTEXT = "Context unavailable."

app = Flask(__name__)

@app.route('/')
def home():
    user_data = {
        "name": "Tonnie Thomsen",
        "role": "Teacher / Educator",
        "objective": "My primary objective is to foster social-emotional development and management, believing in the potential of every student.",
        "skills": [
            "Problem-solving", "Critical thinking", "Time management", 
            "Lesson planning", "Leadership", "Creative writing"
        ],
        "contact": {
            "address": "987 6th Ave, Santa Fe, NM 76543, USA",
            "phone": "[Phone Number]", # Placeholder
            "email": "[Email Address]", # Placeholder
            "website": "www.interestingsite.com"
        },
        "references": "Available upon request",
        "experience": [
            {
                "title": "Teacher",
                "desc": "Maintained classroom management, developed lesson plans."
            }
        ]
    }
    return render_template('index.html', **user_data)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({"response": "Please say something!"})

    try:
        completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": f"You are a helpful AI assistant for Tonnie Thomsen's portfolio. Use the following context to answer questions about him:\n\n{PDF_CONTEXT}\n\nKeep answers concise and professional. If the answer is not in the context, say you don't know."
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            model="llama-3.3-70b-versatile",
        )
        response_text = completion.choices[0].message.content
        return jsonify({"response": response_text})
    except Exception as e:
        print(f"Groq API Error: {e}")
        return jsonify({"response": "Sorry, I'm having trouble connecting to my brain right now."})

if __name__ == '__main__':
    app.run(debug=True)
