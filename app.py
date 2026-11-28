
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

replies = {
    "hello": "Hi! How can I help you?",
    "library": "The library is opposite the admission section.",
    "timings": "College runs from 9 AM to 4 PM.",
    "courses": "We have CSE, ECE, EEE, Mechanical and Civil.",
    "principal": "The principal's chamber is near the library, on the first floor.",
    "hod": "The CSE HOD chamber is on the first floor.",
    "5th sem": "The 5th semester CSE classroom is on the 2nd floor, room 2.",
    "water": "Drinking water is available near the ECE classroom on the first floor.",
    "washroom": "Washrooms are on the ground floor for girls and the second floor for boys.",
    "lab": "CSE labs are in room 5, second floor.",
    "parking": "Parking is available near the gate entrance."
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"].lower().strip()

    for key, answer in replies.items():
        if key in user_message:
            return jsonify({"reply": answer})

    return jsonify({"reply": "Sorry, I don't know that. Please ask about college facilities."})

if __name__ == "__main__":
    app.run(debug=False)
