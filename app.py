from flask import Flask , render_template,redirect, session
from flask import request, url_for
from services.link_checker import analyze_message_and_link 
from services.ml_classifier import classifier_manager
from supabase_client import supabase
import os
from dotenv import load_dotenv
from functools import wraps


app = Flask(__name__)
def login_required(route_function):

    @wraps(route_function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("login"))

        return route_function(*args, **kwargs)

    return wrapper


app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("FLASK_SECRET_KEY is missing from .env")

@app.route("/")
def dash():
    return render_template("dash.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/password")
def password():
    return render_template("p.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not email or not password:
            return render_template(
                "index.html",
                error="Please enter your email and password."
            )

        # Generate display name from email
        display_name = email.split("@")[0]

        try:

            response = supabase.auth.sign_up({
                "email": email,
                "password": password,
                "options": {
                    "data": {
                        "display_name": display_name
                    }
                }
            })

            if response.session is None:

                return render_template(
                    "index.html",
                    success="Account created! Please check your email for verification."
                )

            return redirect(url_for("login"))

        except Exception as error:

            print("Signup error:", error)

            return render_template(
                "index.html",
                error="Registration failed. Please check your details and try again."
            )

    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        try:

            response = supabase.auth.sign_in_with_password({
                "email": email,
                "password": password
            })

            user = response.user

            if user is None:
                return render_template(
                    "login.html",
                    error="Login failed. Please try again."
                )

            # Retrieve registered display name
            metadata = user.user_metadata or {}

            display_name = metadata.get("display_name") or email.split("@")[0]

            # Create Flask session
            session.clear()

            session["user_id"] = user.id
            session["email"] = user.email
            session["display_name"] = display_name

            return redirect(url_for("dash"))

        except Exception as error:

            print("Login error:", error)

            return render_template(
                "login.html",
                error="Invalid credentials or email not verified."
            )

    return render_template("login.html")

@app.route("/guide")
def guide():
    return render_template("hiw.html")

@app.route("/urlcheck", methods=["GET", "POST"])
def url():

    if request.method == "POST":

        url = request.form.get("target_url")

        result = analyze_message_and_link("", url)

        return render_template("url.html", result=result)

    return render_template("url.html", result=None)

@app.route("/auth/google")
def google_login():

    redirect_url = url_for(
        "google_callback",
        _external=True
    )

    response = supabase.auth.sign_in_with_oauth({
        "provider": "google",
        "options": {
            "redirect_to": redirect_url
        }
    })

    return redirect(response.url)



@app.route("/auth/callback")
def google_callback():

    code = request.args.get("code")

    if not code:
        return redirect(url_for("login"))

    try:
        response = supabase.auth.exchange_code_for_session({
            "auth_code": code
        })

        user = response.user

        if not user:
            return redirect(url_for("login"))

        metadata = user.user_metadata or {}

        display_name = (
            metadata.get("display_name")
            or metadata.get("full_name")
            or metadata.get("name")
            or user.email.split("@")[0]
        )

        session.clear()
        session["user_id"] = user.id
        session["email"] = user.email
        session["display_name"] = display_name

        return redirect(url_for("dash"))

    except Exception as error:
        print("Google login error:", error)
        return redirect(url_for("login"))


    

@app.route("/message-checker", methods=["GET", "POST"])
@login_required
def message_checker():

    if request.method == "POST":

        message = request.form.get("message", "").strip()

        if not message:
            return render_template(
                "message_checker.html",
                result=None,
                input_message=""
            )

        

        result = classifier_manager.classify(message)

        

        print("\n--- MODEL EVALUATION ---")
        print(classifier_manager.metrics, flush=True)
        print("\n--- DATASET INFORMATION ---")
        print(classifier_manager.dataset_info)

        return render_template(
            "message_checker.html",
            result=result,
            input_message=message
        )

    return render_template(
        "message_checker.html",
        result=None,
        input_message=""
    )



from flask import (
    Flask, render_template, request,
    redirect, url_for, session
)

load_dotenv()




if __name__ in "__main__":
    app.run(debug=True)


