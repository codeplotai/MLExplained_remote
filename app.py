from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/concepts")
def concepts():
    return render_template("concepts.html")


if __name__ == "__main__":
    app.run(debug=True)