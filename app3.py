from flask import Flask,redirect,url_for

app=Flask(__name__)

@app.route("/")
def home():
    return "hello home page"

@app.route("/welcome")
def welcome():
    return redirect(url_for("home"))

print(app.url_map)
if __name__=="__main__":
    app.run(debug=True)
