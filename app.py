from flask import Flask, render_template, request, redirect

app = Flask(__name__)

posts = []

""" @app.route("/")
def home():
    return render_template("index.html") """

@app.route("/")
def home():
    return "Hello, your website is working!"


@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"]
    message = request.form["message"]

    posts.append({
        "title": title,
        "message": message
    })

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)