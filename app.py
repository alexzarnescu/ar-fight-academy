import os
import json
import uuid
from functools import wraps
from flask import (
    Flask, render_template, request, redirect, url_for, session, flash, jsonify
)
from werkzeug.utils import secure_filename

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "site_data.json")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "gif"}

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "ar-fight-kempo-secret-key-2026")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024 * 1024  # 32MB max upload

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "KempoForTheWin")


def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading data: {e}")
        return {}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("logged_in"):
            flash("Te rugăm să te autentifici pentru a accesa panoul de administrare.", "warning")
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return decorated_function


@app.context_processor
def inject_global_data():
    data = load_data()
    return {
        "general": data.get("general", {}),
        "logged_in": session.get("logged_in", False)
    }


# ==========================================
# PUBLIC ROUTES
# ==========================================

@app.route("/")
def index():
    data = load_data()
    return render_template(
        "index.html",
        page_title="Acasă",
        acasa=data.get("acasa", {}),
        sportivi=data.get("sportivi", [])[:2],
        antrenori=data.get("antrenori", [])[:2],
        recent_albums=data.get("albums", [])[:2]
    )


@app.route("/sportivi")
def sportivi():
    data = load_data()
    return render_template(
        "sportivi.html",
        page_title="Sportivi",
        sportivi=data.get("sportivi", [])
    )


@app.route("/antrenori")
def antrenori():
    data = load_data()
    return render_template(
        "antrenori.html",
        page_title="Antrenori & Sensei",
        antrenori=data.get("antrenori", [])
    )


@app.route("/galerie")
def galerie():
    data = load_data()
    albums = data.get("albums", [])
    selected_album = request.args.get("album", None)
    return render_template(
        "galerie.html",
        page_title="Galerie Foto",
        albums=albums,
        selected_album=selected_album
    )


@app.route("/contact")
def contact():
    data = load_data()
    return render_template(
        "contact.html",
        page_title="Contact",
        general=data.get("general", {})
    )


# ==========================================
# AUTHENTICATION ROUTES
# ==========================================

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if session.get("logged_in"):
        return redirect(url_for("admin_dashboard"))

    if request.method == "POST":
        password = request.form.get("password", "").strip()
        if password == ADMIN_PASSWORD:
            session["logged_in"] = True
            flash("Autentificare reușită! Bun venit în panoul de control.", "success")
            return redirect(url_for("admin_dashboard"))
        else:
            flash("Parolă incorectă! Te rugăm să încerci din nou.", "danger")

    return render_template("admin/login.html", page_title="Autentificare Admin")


@app.route("/admin/logout")
def admin_logout():
    session.clear()
    flash("Ai fost deconectat cu succes.", "info")
    return redirect(url_for("index"))


# ==========================================
# ADMIN DASHBOARD & MANAGEMENT
# ==========================================

@app.route("/admin")
@login_required
def admin_dashboard():
    data = load_data()
    stats = {
        "athletes_count": len(data.get("sportivi", [])),
        "trainers_count": len(data.get("antrenori", [])),
        "albums_count": len(data.get("albums", [])),
        "photos_count": sum(len(a.get("photos", [])) for a in data.get("albums", []))
    }
    return render_template("admin/dashboard.html", page_title="Panou Administrare", stats=stats, data=data)


@app.route("/admin/continut", methods=["GET", "POST"])
@login_required
def admin_continut():
    data = load_data()
    if request.method == "POST":
        # General
        gen = data.setdefault("general", {})
        gen["phone"] = request.form.get("phone", gen.get("phone", "")).strip()
        gen["phone_display"] = request.form.get("phone_display", gen.get("phone_display", "")).strip()
        gen["whatsapp_url"] = request.form.get("whatsapp_url", gen.get("whatsapp_url", "")).strip()
        gen["address"] = request.form.get("address", gen.get("address", "")).strip()
        gen["facebook_url"] = request.form.get("facebook_url", gen.get("facebook_url", "")).strip()
        gen["instagram_url"] = request.form.get("instagram_url", gen.get("instagram_url", "")).strip()
        gen["tiktok_url"] = request.form.get("tiktok_url", gen.get("tiktok_url", "")).strip()
        gen["motto"] = request.form.get("motto", gen.get("motto", "")).strip()
        gen["schedule_days"] = request.form.get("schedule_days", gen.get("schedule_days", "")).strip()
        gen["schedule_kids"] = request.form.get("schedule_kids", gen.get("schedule_kids", "")).strip()
        gen["schedule_adults"] = request.form.get("schedule_adults", gen.get("schedule_adults", "")).strip()

        # Acasa
        ac = data.setdefault("acasa", {})
        ac["hero_title"] = request.form.get("hero_title", ac.get("hero_title", "")).strip()
        ac["hero_subtitle"] = request.form.get("hero_subtitle", ac.get("hero_subtitle", "")).strip()
        ac["mission_title"] = request.form.get("mission_title", ac.get("mission_title", "")).strip()
        ac["mission_subtitle"] = request.form.get("mission_subtitle", ac.get("mission_subtitle", "")).strip()
        ac["mission_p1"] = request.form.get("mission_p1", ac.get("mission_p1", "")).strip()
        ac["mission_p2"] = request.form.get("mission_p2", ac.get("mission_p2", "")).strip()

        save_data(data)
        flash("Datele generale și textele au fost actualizate cu succes!", "success")
        return redirect(url_for("admin_continut"))

    return render_template("admin/content.html", page_title="Editare Conținut", data=data)


# SPORTIVI MANAGEMENT
@app.route("/admin/sportivi", methods=["GET", "POST"])
@login_required
def admin_sportivi():
    data = load_data()
    if request.method == "POST":
        action = request.form.get("action")
        if action == "add":
            new_id = max([s.get("id", 0) for s in data.get("sportivi", [])], default=0) + 1
            name = request.form.get("name", "").strip()
            label = request.form.get("label", "").strip()
            category = request.form.get("category", "").strip()
            achievements_raw = request.form.get("achievements", "")
            achievements = [a.strip() for a in achievements_raw.split("\n") if a.strip()]

            # Handle photo upload
            image_url = "/static/img/arfight-hero.png"
            file = request.files.get("photo")
            if file and allowed_file(file.filename):
                fname = secure_filename(file.filename)
                unique_name = f"athlete_{new_id}_{uuid.uuid4().hex[:6]}_{fname}"
                dest = os.path.join(app.config["UPLOAD_FOLDER"], "athletes", unique_name)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                file.save(dest)
                image_url = f"/static/uploads/athletes/{unique_name}"

            new_athlete = {
                "id": new_id,
                "name": name,
                "label": label or "Sportiv de Performanță",
                "category": category,
                "image": image_url,
                "achievements": achievements
            }
            data.setdefault("sportivi", []).append(new_athlete)
            save_data(data)
            flash(f"Sportivul {name} a fost adăugat cu succes!", "success")

        elif action == "edit":
            athlete_id = int(request.form.get("id"))
            for s in data.get("sportivi", []):
                if s["id"] == athlete_id:
                    s["name"] = request.form.get("name", s["name"]).strip()
                    s["label"] = request.form.get("label", s.get("label", "")).strip()
                    s["category"] = request.form.get("category", s.get("category", "")).strip()
                    achievements_raw = request.form.get("achievements", "")
                    s["achievements"] = [a.strip() for a in achievements_raw.split("\n") if a.strip()]

                    file = request.files.get("photo")
                    if file and allowed_file(file.filename):
                        fname = secure_filename(file.filename)
                        unique_name = f"athlete_{athlete_id}_{uuid.uuid4().hex[:6]}_{fname}"
                        dest = os.path.join(app.config["UPLOAD_FOLDER"], "athletes", unique_name)
                        os.makedirs(os.path.dirname(dest), exist_ok=True)
                        file.save(dest)
                        s["image"] = f"/static/uploads/athletes/{unique_name}"
                    break
            save_data(data)
            flash("Datele sportivului au fost actualizate!", "success")

        elif action == "delete":
            athlete_id = int(request.form.get("id"))
            data["sportivi"] = [s for s in data.get("sportivi", []) if s["id"] != athlete_id]
            save_data(data)
            flash("Sportivul a fost șters.", "info")

        return redirect(url_for("admin_sportivi"))

    return render_template("admin/sportivi.html", page_title="Gestionare Sportivi", sportivi=data.get("sportivi", []))


# ANTRENORI MANAGEMENT
@app.route("/admin/antrenori", methods=["GET", "POST"])
@login_required
def admin_antrenori():
    data = load_data()
    if request.method == "POST":
        trainer_id = int(request.form.get("id"))
        for t in data.get("antrenori", []):
            if t["id"] == trainer_id:
                t["name"] = request.form.get("name", t["name"]).strip()
                t["role"] = request.form.get("role", t["role"]).strip()
                t["rank"] = request.form.get("rank", t["rank"]).strip()
                t["bio"] = request.form.get("bio", t["bio"]).strip()
                credentials_raw = request.form.get("credentials", "")
                t["credentials"] = [c.strip() for c in credentials_raw.split("\n") if c.strip()]

                file = request.files.get("photo")
                if file and allowed_file(file.filename):
                    fname = secure_filename(file.filename)
                    unique_name = f"trainer_{trainer_id}_{uuid.uuid4().hex[:6]}_{fname}"
                    dest = os.path.join(app.config["UPLOAD_FOLDER"], "trainers", unique_name)
                    os.makedirs(os.path.dirname(dest), exist_ok=True)
                    file.save(dest)
                    t["image"] = f"/static/uploads/trainers/{unique_name}"
                break
        save_data(data)
        flash("Datele antrenorului au fost actualizate cu succes!", "success")
        return redirect(url_for("admin_antrenori"))

    return render_template("admin/antrenori.html", page_title="Gestionare Antrenori", antrenori=data.get("antrenori", []))


# GALERIE MANAGEMENT
@app.route("/admin/galerie", methods=["GET", "POST"])
@login_required
def admin_galerie():
    data = load_data()
    if request.method == "POST":
        action = request.form.get("action")

        if action == "create_album":
            title = request.form.get("title", "").strip()
            date = request.form.get("date", "").strip()
            description = request.form.get("description", "").strip()
            album_id = secure_filename(title.lower().replace(" ", "-")) or f"album-{uuid.uuid4().hex[:6]}"

            new_album = {
                "id": album_id,
                "title": title,
                "date": date,
                "description": description,
                "photos": []
            }
            data.setdefault("albums", []).append(new_album)
            save_data(data)
            flash(f"Albumul «{title}» a fost creat cu succes!", "success")

        elif action == "upload_photos":
            album_id = request.form.get("album_id")
            caption = request.form.get("caption", "").strip()
            uploaded_files = request.files.getlist("photos")

            album = next((a for a in data.get("albums", []) if a["id"] == album_id), None)
            if album:
                count = 0
                for f in uploaded_files:
                    if f and allowed_file(f.filename):
                        fname = secure_filename(f.filename)
                        unique_name = f"{album_id}_{uuid.uuid4().hex[:6]}_{fname}"
                        dest = os.path.join(app.config["UPLOAD_FOLDER"], "gallery", unique_name)
                        os.makedirs(os.path.dirname(dest), exist_ok=True)
                        f.save(dest)
                        photo_url = f"/static/uploads/gallery/{unique_name}"
                        album.setdefault("photos", []).append({
                            "url": photo_url,
                            "caption": caption or album["title"]
                        })
                        count += 1
                save_data(data)
                flash(f"Au fost încărcate {count} fotografii în albumul «{album['title']}»!", "success")
            else:
                flash("Albumul specificat nu a fost găsit.", "danger")

        elif action == "delete_photo":
            album_id = request.form.get("album_id")
            photo_url = request.form.get("photo_url")
            album = next((a for a in data.get("albums", []) if a["id"] == album_id), None)
            if album:
                album["photos"] = [p for p in album.get("photos", []) if p["url"] != photo_url]
                save_data(data)
                flash("Fotografia a fost ștearsă din album.", "info")

        elif action == "delete_album":
            album_id = request.form.get("album_id")
            data["albums"] = [a for a in data.get("albums", []) if a["id"] != album_id]
            save_data(data)
            flash("Albumul și fotografiile asociate au fost șterse.", "info")

        return redirect(url_for("admin_galerie"))

    return render_template("admin/galerie.html", page_title="Gestionare Galerie Foto", albums=data.get("albums", []))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
