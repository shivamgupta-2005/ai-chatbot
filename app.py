from flask import Flask, render_template, request
from db import db, ChatLog
from model import get_response

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///chatlog.db"
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_text = request.form["msg"]
    bot_reply = get_response(user_text)

    new_log = ChatLog(user_message=user_text, bot_response=bot_reply)
    db.session.add(new_log)
    db.session.commit()

    return bot_reply

if __name__ == "__main__":
    app.run(debug=True)
