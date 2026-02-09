# from flask import Flask,redirect,url_for

# app=Flask(__name__)

# @app.route("/")
# def home():
#     return "hello home page"

# @app.route("/welcome")
# def welcome():
#     return redirect(url_for("home"))

# print(app.url_map)
# if __name__=="__main__":
#     app.run(debug=True,port=5001)

from bs4 import BeautifulSoup
import requests


req=requests.get("https://www.nseindia.com/market-data/live-equity-market?symbol=NIFTY%2050")


print(req)
