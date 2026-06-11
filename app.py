from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/templates/concepts")
def concepts():
    return render_template("concepts/concepts.html")

@app.route("/templates/concepts/regression")
def regression():
    return render_template("concepts/regression.html")

if __name__ == "__main__":
    app.run(debug=True)