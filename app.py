from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Fake database
users = {
    "wiener": {
        "password": "peter",
        "email": "wiener@example.com",
        "apikey": "WIENER-12345"
    },
    "carlos": {
        "password": "montoya",
        "email": "carlos@example.com",
        "apikey": "CARLOS-67890"
    }
}

@app.route("/")
def home():
    return redirect("/login")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username]["password"] == password:

            session["user"] = username

            return redirect(f"/account?id={username}")

        return "Invalid credentials"

    return render_template("login.html")


# Vulnerable IDOR route
@app.route("/account")
def account():

    if "user" not in session:
        return redirect("/login")

    user_id = request.args.get("id")

    if user_id in users:
        return render_template(
            "account.html",
            username=user_id,
            email=users[user_id]["email"],
            apikey=users[user_id]["apikey"]
        )

    return "User not found"


@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
