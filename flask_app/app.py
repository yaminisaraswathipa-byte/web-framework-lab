from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/hello/<name>")
def hello(name):
    return render_template("hello.html", name=name)

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    return redirect(url_for("hello", name=name))

if __name__ == "__main__":
    app.run(debug=True)