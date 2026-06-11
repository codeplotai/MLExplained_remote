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





@app.route("/templates/foundations")
def foundations():
    return render_template("foundations/foundations.html")

@app.route("/templates/python_for_ml")
def python_for_ml():
    return render_template("python_for_ml/python_for_ml.html")

@app.route("/templates/mlops")
def mlops():
    return render_template("mlops/mlops.html")

@app.route("/templates/interview")
def interview():
    return render_template("interview/interview.html")

@app.route("/templates/projects")
def projects():
    return render_template("projects/projects.html")




@app.route("/development-log")
def development_log():

    with open(
        "content/foundations/general/develop.md",
        encoding="utf-8"
    ) as f:
        content = f.read()

    return render_template(
        "development_log.html",
        content=content
    )



if __name__ == "__main__":
    app.run(debug=True)