from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from langchain_perplexity import ChatPerplexity
from langchain.schema import HumanMessage
import os
from analyze import run_bandit, run_pylint
from dotenv import load_dotenv

load_dotenv()

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

model = ChatPerplexity(temperature=0, model="sonar")  # Adjust 'model' if you have specific access

def sonar_code_review(code):
    try:
        prompt = (
            "You are a Python code reviewer and security expert.\n"
            "Review this code for bugs, security issues, and best practices:\n\n"
            f"{code}"
        )
        response = model.invoke([HumanMessage(content=prompt)])
        return getattr(response, 'content', str(response))
    except Exception as e:
        return f"AI review error: {e}"
    
def remove_file_safely(file_path):
    try:
        os.remove(file_path)
    except Exception as delete_err:
        print(f"Failed to remove file {file_path}: {delete_err}")

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    try:
        if request.method == 'POST':
            # File upload and overwrite logic
            f = request.files.get('file')
            if not f:
                return "<h2>No file provided.</h2>", 400

            fname = secure_filename(f.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], fname)

            # Overwrite old file if exists
            if os.path.exists(file_path):
                remove_file_safely(file_path)

            # Save new file safely
            try:
                f.save(file_path)
            except Exception as save_err:
                print(f"Error saving file: {save_err}")
                return f"<h2>Error saving file: {save_err}</h2>", 500

            # Read code from file
            try:
                with open(file_path, "r") as infile:
                    code = infile.read()
            except Exception as read_err:
                print(f"Error reading uploaded file: {read_err}")
                return f"<h2>Error reading file: {read_err}</h2>", 500

            print("Running analyses Bandit...")
            try:
                bandit_report = run_bandit(file_path)
            except Exception as bandit_err:
                bandit_report = f"Bandit analysis error: {bandit_err}"

            print("Running analyses Pylint...")
            try:
                pylint_report = run_pylint(file_path)
            except Exception as pylint_err:
                pylint_report = f"Pylint analysis error: {pylint_err}"

            print("Getting AI feedback...")
            try:
                ai_feedback = sonar_code_review(code)
            except Exception as ai_err:
                ai_feedback = f"AI feedback error: {ai_err}"

            # Remove uploaded file after processing
            remove_file_safely(file_path)

            return render_template(
                'report.html',
                bandit=bandit_report,
                pylint=pylint_report,
                ai_feedback=ai_feedback
            )
        return render_template('index.html')
    except Exception as e:
        import traceback
        traceback.print_exc()
        return f"<h1>Internal Server Error</h1><pre>{str(e)}</pre>", 500

if __name__ == "__main__":
    app.run(debug=True)
