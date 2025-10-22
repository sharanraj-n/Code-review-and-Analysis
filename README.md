# Code Review Assistant

This is a Flask-based web app for interactive Python code review, combining:
- **Static analysis:** Bandit (security), Pylint (style/lint)
- **AI-powered feedback:** Perplexity Sonar (via LangChain)
- **Modern Bootstrap UI:** File upload form and tabbed results view

---

## Features

- Upload a Python `.py` file for analysis and review.
- Get results in three tabs: **AI Response**, **Bandit**, **Pylint**
- AI feedback is copyable/editable in the results UI.
- Loader modal for smooth user experience.
- Files are automatically cleaned up after running.
- Robust error handling for reliability.

---

## Setup Instructions

### 1. Clone the Repository

git clone [<repo>(https://github.com/sharanraj-n/Code-review-and-Analysis)
cd code_review_assistant

### 2. Create a Virtual Environment

python3 -m venv venv
source venv/bin/activate # On Windows: venv\Scripts\activate

### 3. Install Requirements

pip install -r requirements.txt

Your `requirements.txt` should include:

flask
bandit
pylint
python-dotenv
langchain
langchain-perplexity


### 4. Obtain Perplexity API Key
- Sign up for [Perplexity AI](https://www.perplexity.ai/) and get your API key.

### 5. Set Up Environment Variables
Update API key in the .env file.

PERPLEXITY_API_KEY=pk-xxxxxxxxxxxxxxxxxxxxxxxxxxx

### 6. Directory Structure

code_review_assistant/
├── app.py
├── analyze.py
├── requirements.txt
├── .env
├── uploads/
└── templates/
├── index.html
└── report.html

### 7. Run the App

python app.py

Navigate to [http://127.0.0.1:5000/](http://127.0.0.1:5000/) in your browser.

---

## Usage Guide

1. Upload a `.py` file using the homepage form.
2. Wait while the loader appears (analysis in progress).
3. Browse results in three tabs:
   - **AI Response:** Editable, copy-friendly code/feedback.
   - **Bandit:** Python security linting output.
   - **Pylint:** Python style/linting output.
4. Click "Upload another file" to restart.

---

## Troubleshooting

- **ERR_EMPTY_RESPONSE:** Check your console for exceptions; the app is designed to display errors in the browser so you know what went wrong.
- **Permission errors:** Ensure the `uploads/` folder is writable.
- **Bandit/Pylint errors:** Make sure both are installed in your environment.

---

## Customization

- For advanced editing, you may replace the `<textarea>` in report.html with [Ace](https://ace.c9.io/) or [Monaco Editor](https://microsoft.github.io/monaco-editor/).
- For larger files or multiple uploads, consider using a unique filename per upload.

---

## Dependencies

- Flask
- Bandit
- Pylint
- LangChain & LangChain-Perplexity
- python-dotenv

---

## License

This code is provided for personal and educational purposes. For commercial use, please check all dependency licenses.

---

**Enjoy safer, smarter code reviews!**
