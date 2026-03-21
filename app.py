from flask import Flask, request, send_file, render_template
from PyPDF2 import PdfReader
import pandas as pd
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key="YOUR_NEW_API_KEY")

def extract_text(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    text = extract_text(file)

    prompt = f"Extract RS Dag, LR Dag, Khatian, Area from this:\n{text}"

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    df = pd.DataFrame([{"Result": res.choices[0].message.content}])
    df.to_excel("report.xlsx", index=False)

    return send_file("report.xlsx", as_attachment=True)

app.run()







































