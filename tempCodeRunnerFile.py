
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        return f"""
        <h1>Login Berhasil!</h1>
        <p>Selamat datang, {username}!</p>
        <a href="/login">Kembali ke Login</a>
        """

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)
