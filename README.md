
# HelpDesk AI – FAQ Chatbot

A responsive IT Helpdesk FAQ chatbot built with Python, Flask, NLTK preprocessing, TF-IDF and cosine similarity.

## Features
- Natural-language FAQ matching using TF-IDF and cosine similarity.
- NLTK tokenization and stemming for text preprocessing.
- 30 curated IT support FAQs across accounts, network, email, security, software and hardware.
- Responsive chat interface with suggested questions.
- Confidence threshold and fallback response for unmatched questions.
- JSON-based FAQ knowledge base that is easy to extend.

## Requirements
- Python 3.9 or newer
- Internet connection on the first run to install Python packages

## Run on Windows
1. Extract the ZIP file.
2. Make sure Python is installed and added to PATH.
3. Double-click `run.bat`.
4. Wait for dependencies to install and the server to start.
5. Open `http://127.0.0.1:5000` in your browser.

The first launch can take a few minutes because Python packages are installed into a local `.venv` folder. Later launches reuse that environment.

## Run manually
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Test questions
- How do I reset my password?
- My Wi-Fi is not working.
- I cannot receive emails.
- How can I install approved software?
- What is phishing?
- My printer is not printing.

Try an unrelated question to test the fallback response.

## API
- `GET /` – chatbot web interface
- `POST /api/chat` – JSON body: `{"message": "How do I reset my password?"}`
- `GET /api/health` – application health check

## Project structure
```text
CodeAlpha_FAQChatbot/
├── app.py
├── chatbot.py
├── requirements.txt
├── run.bat
├── README.md
├── data/
│   └── faqs.json
├── templates/
│   └── index.html
└── static/
    ├── css/style.css
    └── js/chat.js
```

## Notes
This is a retrieval-based FAQ assistant, not a generative AI model. It selects the closest matching FAQ from its knowledge base. Do not enter passwords, private data or confidential information.
