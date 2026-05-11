from flask import Flask
website = Flask(__name__)
@website.route("/") 
def Hello():
    return "Hello, Users!"
@website.route("/about")
def about():
    return "this is about page"
