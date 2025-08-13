from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home(): 
    return render_template("index.html")


@app.route('/vision')
def vision(): 
    return render_template("vision.html")

@app.route('/mision')
def mision(): 
    return render_template("mision.html")


if __name__ == "__main__":
    app.run(debug=True, port=8000)