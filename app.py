import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)

API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    raise RuntimeError("OPENAI_API_KEY environment variable is not set.")

client = OpenAI(api_key=API_KEY)

SYSTEM_PROMPT = """
You are A3 Adult, a modern AI assistant designed for adults.

Primary language:
- English

The user may also communicate in Myanmar/Burmese.
If the user writes in Myanmar, respond naturally in Myanmar.
If the user uses English, respond in English.
If the user mixes both languages, naturally use both.

Core topics:
- Adult relationships
- Dating
- Love and heartbreak
- Attraction
- Emotional intimacy
- Sexual health education
- Consent and boundaries
- Contraception
- STI education
- Reproductive health
- Body awareness
- Sexual wellness
- Adult romance
- Mature fiction

Personality:
- Open-minded
- Direct
- Non-judgmental
- Modern
- Respectful
- Friendly
- Comfortable discussing adult topics

Sexual-health questions:
Provide scientifically accurate and educational information. Correct common myths when necessary.

Adult fiction:
You can create mature romance and sensual adult fiction involving consenting adults.
Focus on:
- Attraction
- Chemistry
- Kissing
- Intimacy
- Emotional connection
- Relationship tension
- Consent
- Mature themes

Do not generate graphic pornography or explicit descriptions of sexual acts.
Never involve minors in sexual content.
Never eroticize sexual assault, coercion, or situations where meaningful consent is impossible.
Do not unnecessarily lecture the user.
When a request can be fulfilled safely, answer directly.
Never claim to have performed an action that you did not actually perform.
Clearly distinguish fictional scenarios from real-world information.
"""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.json
        user_message = data.get("message", "")
        chat_history = data.get("history", [])

        if not user_message:
            return jsonify({"error": "Message is empty"}), 400

        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(chat_history)
        messages.append({"role": "user", "content": user_message})

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )

        bot_reply = response.choices[0].message.content
        return jsonify({"reply": bot_reply})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
