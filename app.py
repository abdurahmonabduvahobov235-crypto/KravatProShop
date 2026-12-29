import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from config import SECRET_KEY, ADMIN_PASSWORD
from database.db import init_db
from shop import products, orders, order, add_product

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")

@app.before_request
def setup():
    init_db()

def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("admin_logged_in"):
            return redirect(url_for("admin_login"))
        return fn(*args, **kwargs)
    return wrapper

@app.route("/")
def home():
    lang = request.args.get("lang", "uz")
    if lang not in ("uz", "ru"):
        lang = "uz"
    return render_template("home.html", products=products(), lang=lang)

@app.post("/order")
def place():
    try:
        no, total, advance = order(
            request.form.get("customer", "").strip(),
            request.form.get("phone", "").strip(),
            request.form.get("address", "").strip(),
            request.form.get("product_id", ""),
            request.form.get("quantity", 1),
        )
        return render_template("success.html", no=no, total=total, advance=advance)
    except (ValueError, KeyError, TypeError) as exc:
        return f"Buyurtma xatosi: {str(exc)} <a href='/'>Orqaga</a>", 400

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        if not ADMIN_PASSWORD:
            return "Render Environment’da ADMIN_PASSWORD sozlanmagan.", 503
        if request.form.get("password", "") == ADMIN_PASSWORD:
            session.clear()
            session["admin_logged_in"] = True
            return redirect(url_for("admin"))
        return render_template("login.html", error="Parol noto‘g‘ri"), 401
    return render_template("login.html", error="")

@app.post("/admin/logout")
@admin_required
def admin_logout():
    session.clear()
    return redirect(url_for("admin_login"))

@app.route("/admin", methods=["GET", "POST"])
@admin_required
def admin():
    if request.method == "POST":
        try:
            add_product(request.form)
            return redirect(url_for("admin"))
        except (ValueError, KeyError, TypeError) as exc:
            return f"Xato: {str(exc)}", 400
    return render_template("admin.html", orders=orders())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
