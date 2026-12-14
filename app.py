import os

from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    redirect,
    url_for,
    session,
    flash
)

from database import (
    create_tables,
    verify_admin,
    add_faq,
    get_all_faqs,
    get_faq_by_id,
    update_faq,
    delete_faq,
    save_chat,
    get_chat_history,
    get_dashboard_stats
)

from chatbot import get_chatbot_response


app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "change-this-development-secret-before-deployment"
)

create_tables()


# ---------------- HOME PAGE ----------------

@app.route("/")
def home():

    return render_template("index.html")


# ---------------- CHAT API ----------------

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}

    user_question = data.get("message", "").strip()

    if not user_question:

        return jsonify({
            "response": "Please enter a question."
        }), 400

    if len(user_question) > 1000:

        return jsonify({
            "response": "Please keep your question under 1000 characters."
        }), 400

    answer = get_chatbot_response(user_question)

    save_chat(user_question, answer)

    return jsonify({
        "response": answer
    })


# ---------------- ADMIN LOGIN ----------------

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if session.get("admin_logged_in"):
        return redirect(url_for("admin_dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if verify_admin(username, password):

            session.clear()
            session["admin_logged_in"] = True
            session["admin_username"] = username

            return redirect(url_for("admin_dashboard"))

        flash("Invalid username or password.", "error")

    return render_template("login.html")


# ---------------- ADMIN DASHBOARD ----------------

@app.route("/admin")
def admin_dashboard():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    faqs = get_all_faqs()
    history = get_chat_history()
    stats = get_dashboard_stats()

    return render_template(
        "admin.html",
        faqs=faqs,
        history=history,
        stats=stats
    )


# ---------------- ADD FAQ ----------------

@app.route("/admin/add", methods=["POST"])
def admin_add_faq():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    question = request.form.get("question", "").strip()
    answer = request.form.get("answer", "").strip()

    if question and answer:

        add_faq(question, answer)

        flash("FAQ added successfully!", "success")

    else:

        flash("Both question and answer are required.", "error")

    return redirect(url_for("admin_dashboard"))


# ---------------- UPDATE FAQ ----------------

@app.route("/admin/update/<int:faq_id>", methods=["POST"])
def admin_update_faq(faq_id):

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    question = request.form.get("question", "").strip()
    answer = request.form.get("answer", "").strip()

    faq = get_faq_by_id(faq_id)

    if faq and question and answer:

        update_faq(faq_id, question, answer)

        flash("FAQ updated successfully!", "success")

    else:

        flash("Unable to update FAQ. Check the entered details.", "error")

    return redirect(url_for("admin_dashboard"))


# ---------------- DELETE FAQ ----------------

@app.route("/admin/delete/<int:faq_id>", methods=["POST"])
def admin_delete_faq(faq_id):

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    delete_faq(faq_id)

    flash("FAQ deleted successfully!", "success")

    return redirect(url_for("admin_dashboard"))


# ---------------- ADMIN LOGOUT ----------------

@app.route("/admin/logout")
def admin_logout():

    session.clear()

    return redirect(url_for("admin_login"))


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    app.run(debug=True)