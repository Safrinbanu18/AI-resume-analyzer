from flask import Flask, render_template, request, jsonify
import pdfplumber
import re

app = Flask(__name__)

# ---------------- PDF Extraction ----------------
def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    text = re.sub(r'\s+', ' ', text)
    return text.lower()

# ---------------- Skill Analysis ----------------
def analyze_resume(text):
    # Define your skill list
    skills = ["python", "java", "html", "css", "javascript", "flask", "django", 
              "machine learning", "deep learning", "sql", "cyber security"]

    found = []
    missing = []

    for skill in skills:
        if skill in text:
            found.append(skill)
        else:
            missing.append(skill)

    coverage = (len(found) / len(skills)) * 100

    # Simple AI Summary logic (mocked)
    if "flask" in found or "django" in found:
        summary = "This candidate is strong in backend development."
    elif "machine learning" in found:
        summary = "This candidate has moderate AI/ML knowledge."
    else:
        summary = "This candidate has basic technical skills."

    result = {
        "coverage": round(coverage, 2),
        "found": found,
        "missing": missing,
        "summary": summary
    }
    return result

# ---------------- Flask Routes ----------------
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'resume' not in request.files:
        return jsonify({"error": "No file uploaded"})

    pdf = request.files['resume']
    if pdf.filename == '':
        return jsonify({"error": "No selected file"})

    pdf.save("temp.pdf")
    text = extract_text_from_pdf("temp.pdf")
    result = analyze_resume(text)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
