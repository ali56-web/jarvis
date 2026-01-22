from flask import Flask,render_template , request
import requests

app = Flask(__name__)


API_KEY = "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"
API_URL = "https://openrouter.ai/api/v1/chat/completions"

def chat_deepseek(messages, model="deepseek/deepseek-chat"):
    """
    messages: list of dicts, e.g.
      [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello, how are you?"},
        {"role" :  "system"  ,   "content":  "Your  name is Jarvis  and  you are created by   ALi-Hassan"}
      ]
    model: string name of the DeepSeek model you want to use
    """
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    body = {
        "model": model,
        "messages": messages,
        # Optional additional parameters:
        "temperature": 0.7,
        "max_tokens": 500
    }

    response = requests.post(API_URL, headers=headers, json=body)
    # If the response code is not 200-OK, raise an error
    response.raise_for_status()
    data = response.json()

    # Return the assistant’s message content
    return data["choices"][0]["message"]["content"]






@app.route('/')
def start():
    return  render_template("index.html")

@app.route('/query' , methods = ["GET","POST"])

def query():

    result = None
    if request.method == "POST":
        question = request.form.get("message")
        reply = [
            {"role": "system", "content": "You are Jarvis, an AI assistant created by Ali Hassan."},
            {"role": "system", "content": "If someone ask you to write a code in any language , quotations , some sort of information always reponse  that using headings and spacings to make the response more  user-friendly"},
            {"role": "user", "content": question }
        ]
        result = chat_deepseek(reply)
       
    
    return render_template("index.html" , result=result)


app.run(debug=False , host='0.0.0.0')
