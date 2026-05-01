
    api_key=



from flask import Flask, request, jsonify, render_template_string
import os
from openai import OpenAI

app = Flask(__name__)

# =====================================================
# 🔐 GROQ CLIENT
# =====================================================
client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

# =====================================================
# 🌐 OPTIONAL UI (for local testing)
# =====================================================
HTML = """
<h2>TXT File AI Processor (Groq)</h2>

<form method="post" action="/upload" enctype="multipart/form-data">
    <input type="file" name="file">
    <button type="submit">Upload & Process</button>
</form>

{% if response %}
<h3>AI Response:</h3>
<p>{{response}}</p>
{% endif %}
"""

@app.route("/")
def home():
    return render_template_string(HTML)

# =====================================================
# 🤖 GROQ FUNCTION
# =====================================================
def call_groq(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"

# =====================================================
# 🚀 LOCAL FILE UPLOAD (FOR TESTING ONLY)
# =====================================================
@app.route("/upload", methods=["POST"])
def upload_file():

    file = request.files.get("file")

    if not file:
        return render_template_string(HTML, response="No file uploaded")

    prompt = file.read().decode("utf-8")

    result = call_groq(prompt)

    return render_template_string(HTML, response=result)

# =====================================================
# 🚀 MAIN API FOR LAMBDA (ASSIGNMENT CORE)
# =====================================================
@app.route("/api/generate-from-file", methods=["POST"])
def generate_from_file():

    data = request.get_json()
    prompt = data.get("prompt")

    if not prompt:
        return jsonify({"error": "No prompt provided"}), 400

    result = call_groq(prompt)

    return jsonify({
        "result": result
    })

# =====================================================
# ▶️ RUN APP
# =====================================================
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)