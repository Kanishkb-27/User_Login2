from flask import Flask,render_template,request
app=Flask(__name__)
users={
    "admin":"1234","kanishk":"2244","guest":"1010"
}
@app.route("/login",methods=["GET","POST"])
def login():
    msg=""
    if request.method=="POST":
        username=request.form["username"]
        password=request.form["password"]
        if username in users and users[username]==password:
            msg="Logged in successfully"
            return render_template(
                "welcome.html",msg=msg,name=username
            )
        else:
            msg="Incorrect credentials"
    return render_template("login.html",msg=msg)
if __name__=="__main__":
    app.run(debug=True)