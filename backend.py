import webbrowser
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple chatbot logic
def chatbot_response(user_message):
    user_message = user_message.lower()

    if "hello" in user_message:
        return "Hi! How can I help you?"
    elif "your name" in user_message:
        return "I am a Python chatbot 🤖"
    elif "how are you" in user_message:
        return "I'm fine! What about you?"
    elif "bye" in user_message:
        return "Goodbye!"
    elif "youtube" in user_message:
         webbrowser.open("https://www.youtube.com")
         return "Opening YouTube..." 
    elif "whatsapp" in user_message:
         webbrowser.open("https://web.whatsapp.com")
         return "Opening WhatsApp..."
    elif "chatgpt" in user_message:
         webbrowser.open("https://chat.openai.com")
         return "Opening ChatGPT..." 
    elif "chrome" in user_message:
         webbrowser.open("https://www.google.com")
         return "Opening Chrome..."
    
    else:
        return "Sorry, I don't understand."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_text = request.form["msg"]
    response = chatbot_response(user_text)
    return jsonify(response=response)


if __name__ == "__main__":
    app.run(debug=True, port=3000)
