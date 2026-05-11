from flask import Flask ,request ,redirect ,uril_for ,session ,Response
app = Flask(__name__)
@app.route("/",methods=["Get" ,"Post"])
def login():
    username = request.form.get("usernme")
    password = request.form.get("password")

