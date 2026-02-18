# Unscrollable Dashboard Portfolio

A simple, unscrollable dashboard-style portfolio website built with Flask, HTML, CSS, and integrated with an AI chatbot using Groq.

## Features
- **Dashboard Layout**: Single-screen view with no scrolling needed on standard desktops.
- **AI Chatbot**: Minimizable chat widget powered by Groq's `llama-3.3-70b-versatile` model, capable of answering questions based on the portfolio owner's details.
- **PDF Context**: Automatically extracts content from `Document.pdf` to context-aware answers.

## Local Setup

1. **Clone the repository** (if applicable) or download source.

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Configuration**:
   - Create a `.env` file in the root directory.
   - Add your Groq API key:
     ```
     GROQ_API_KEY=your_groq_api_key_here
     ```
   *(Note: A `.env` file with the provided key has been created for you locally)*

4. **Run the Application**:
   ```bash
   python app.py
   ```

5. **Visit**: `http://127.0.0.1:5000`

## Deployment on Render

1. Create a new **Web Service** on Render.
2. Connect your repository.
3. **Build Command**: `pip install -r requirements.txt`
4. **Start Command**: `gunicorn app:app`
5. **Environment Variables**:
   - Add `GROQ_API_KEY` with your actual API key value.
   - Add `PYTHON_VERSION` (optional, e.g., 3.9.0).

## Project Structure
- `app.py`: Main Flask application.
- `templates/`: HTML templates.
- `static/`: CSS and JavaScript files.
- `extract_pdf.py`: Helper script for PDF extraction logic (integrated into app.py).
- `Document.pdf`: Source of portfolio data.
