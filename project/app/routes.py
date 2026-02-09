from flask import render_template,Blueprint, request, redirect, url_for

komnata = Blueprint("main", __name__)

users = ["Alice", "Bob", "Charlie"]

@komnata.route("/")
def index():
    return render_template("index.html")


@komnata.route("/users")
def users_page():
    return render_template("users.html", users=users)


@komnata.route("/users/<name>")
def get_user(name):
    if name in users:
        return render_template("user.html", name=name)
    else:
        return render_template("404.html", name=name), 404
    

@komnata.route("/add-user", methods=["GET", "POST"])
def add_user():
    if request.method == "POST":
       
        name = request.form.get("name")
        if name:
            users.append(name)  
       
        return redirect(url_for("main.users_page"))
    
   
    return render_template("add_user.html")