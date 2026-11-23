from flask import Flask , render_template,redirect

app=Flask(__name__)

@app.route("/")
def dash():
    return render_template("dash.html")


@app.route("/password")
def password():
    return render_template("p.html")


@app.route("/signup")
def signup():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/guide")
def guide():
    return render_template("hiw.html")

@app.route("/urlcheck")
def url():
    return render_template("url.html")


if __name__ in "__main__":
    app.run(debug=True)


