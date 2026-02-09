from flask import Flask
print("LOADED MY FILE")
app=Flask(__name__)

@app.route("/")
def home():
    return "My first app!!let go!!!!!!!!!"

@app.route("/demo")
def demo():
    return "My demo app!!let go!!!!!!!!!"
print(app.url_map)

if __name__ == "__main__":
    app.run(debug=True)
