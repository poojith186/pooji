from flask import Flask, request, render_template_string
import requests
import os

app = Flask(__name__)

API_KEY = os.getenv("API_KEY")
URL = "https://openrouter.ai/api/v1/chat/completions"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>PoojithAI</title>
    <style>
        body{
    font-family:Arial,sans-serif;
    background:#121212;
    color:white;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}
        .chat{
    width:420px;
    height:600px;
    background:#171717;
    padding:20px;
    border-radius:15px;
    box-shadow:0 0 20px rgba(0,0,0,0.5);
}
        h2{
            text-align:center;
        }
        input[type=text]{
    width:75%;
    padding:12px;
    background:#2a2a2a;
    color:white;
    border:1px solid #555;
    border-radius:10px;
    outline:none;
}
        button{
    padding:12px 18px;
    border:none;
    border-radius:10px;
    background:#10a37f;
    color:white;
    cursor:pointer;
}
        .reply{
            margin-top:20px;
            background:#eeeeee;
            padding:10px;
            border-radius:8px;
        }
        .message{
    padding:12px;
    margin:12px 0;
    max-width:80%;
    line-height:1.5;
}

.user{
    background:#2f80ed;
    color:white;
    margin-left:auto;
    border-radius:12px 12px 0 12px;
}
.ai{
    background:#2a2a2a;
    color:white;
    margin-right:auto;
    border-radius:12px 12px 12px 0;
}
    </style>
</head>
<body>

<div class="chat">
<h2>🤖 Rev AI</h2>

<form method="POST">
<input type="text" name="message" placeholder="Ask me anything..." required>
<button type="submit">Send</button>
</form>

{% if user %}
<p><b>You:</b> {{user}}</p>
{% endif %}

{% for msg in messages %}
<div class="message {{msg.role}}">
<b>{{msg.role}}:</b><br>
<pre style="white-space: pre-wrap; font-family: Arial, sans-serif;">{{msg.text}}</pre>
</div>
{% endfor %}

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    messages = []

    if request.method == "POST":
        user = request.form["message"]

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "meta-llama/llama-3.1-8b-instruct",
            "messages": [
                {
                    "role": "system",
                    "content": "Your name is PPK AI. You were created by Poojith. Always introduce yourself as Rev AI. Be friendly, helpful, and format answers clearly using paragraphs, bullet points, and numbered lists when appropriate."
                },
                {
                    "role": "user",
                    "content": user
                }
            ]
        }

        response = requests.post(URL, headers=headers, json=data)

        if response.status_code == 200:
            reply = response.json()["choices"][0]["message"]["content"]
        else:
            reply = f"Error: {response.status_code}"
        messages.append({"role": "user", "text": user})
        messages.append({"role": "ai", "text": reply})

    return render_template_string(HTML, messages=messages)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
