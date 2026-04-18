from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    email = request.form["email"]
    password = request.form["password"]

    # validation
    if len(name) < 3:
        return "Xatolik: Ism 3 harfdan kam bo'lmasligi kerak!"

    if "@" not in email:
        return "Xatolik: Email ichida @ bo'lishi shart!"

    if len(password) <= 6:
        return "Xatolik: Password 6 tadan katta bo'lishi kerak!"

    return f"Success! Ism: {name}, Email: {email}"


if __name__ == "__main__":
    app.run(debug=True)
