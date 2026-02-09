from flask import Flask,redirect,url_for

app1=Flask(__name__)

@app1.route("/")
def home():
    return "hello home page"

@app1.route("/welcome")
def welcome():
    return redirect(url_for("home"))


if __name__=="__main__":
    app1.run(debug=True)
