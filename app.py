from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import  wraps

import pymysql
from werkzeug.security import generate_password_hash, check_password_hash
import math

app = Flask(__name__)

# ─────────────────────────────────────────────
#  CONFIG MySQL
# ─────────────────────────────────────────────
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",  # ton mot de passe
    "database": "gestion_annonces_de_ventes",
    "cursorclass": pymysql.cursors.Cursor
}


def get_db():
    """Crée une nouvelle connexion à chaque appel (évite InterfaceError)."""
    return pymysql.connect(**DB_CONFIG)


app.secret_key = 'secret_key_hna'


# ─────────────────────────────────────────────
#  Login
# ─────────────────────────────────────────────
# ─── Decorator ───

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash("⚠️ Vous devez vous connecter pour accéder à cette page.", "warning")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        db = get_db()
        cursor = db.cursor()
        # جلب بيانات المستخدم بناءً على الإيميل
        cursor.execute("SELECT * FROM utilisateur WHERE Email_user=%s", (email,))
        user = cursor.fetchone()
        cursor.close()
        db.close()

        # التحقق من وجود المستخدم وصحة كلمة المرور
        if user and check_password_hash(user[4], password):
            session.permanent = True  # تأمين بقاء الجلسة نشطة للتوجيه
            session['user_id'] = user[0]
            session['user_name'] = user[1]
            session['user_role'] = user[5]

            # التوجيه بناءً على الرتبة المخزنة في قاعدة البيانات
            if user[5] == 'admin':
                return redirect(url_for('dashboard'))
            else:
                return redirect(url_for('user_dashboard'))
        else:
            flash('Email ou mot de passe incorrect', 'error')
            return render_template('login.html')

    return render_template('login.html')

@app.route('/bienvenue')
@login_required
def bienvenue():
    return render_template('bienvenue.html')

@app.route('/logout')
def logout():

    session.clear()
    # يفضل التوجيه لـ user_dashboard ليرى المنتجات كزائر بعد الخروج
    return redirect(url_for('user_dashboard'))
# ─────────────────────────────────────────────
#  PAGE PRINCIPALE
# ─────────────────────────────────────────────
@app.route('/index')
@login_required
def index():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM utilisateur")
        users = cursor.fetchall()
        cursor.execute("SELECT * FROM annonce")
        annonces = cursor.fetchall()
        cursor.execute("SELECT * FROM produit")
        produits = cursor.fetchall()
        cursor.execute("SELECT * FROM image")
        images = cursor.fetchall()
        cursor.execute("SELECT * FROM categorie")
        categories = cursor.fetchall()

        cursor.close()
        db.close()
        return render_template('user_dashboard.html',
                               users=users,
                               annonces=annonces,
                               produits=produits,
                               images=images,
                               categories=categories,
                               filters = {
                                      'category': None,
                                      'product': None,
                                      'max_price': None
                                         }
                               )


@app.route('/dashboard')
@login_required
def dashboard():
    if session.get('user_role') != 'admin':
        return redirect(url_for('user_dashboard'))

    db = get_db()
    cursor = db.cursor()

    # جلب كافة البيانات للإحصائيات
    cursor.execute("SELECT * FROM utilisateur")
    users = cursor.fetchall()

    cursor.execute("SELECT * FROM categorie")
    categories = cursor.fetchall()

    cursor.execute("SELECT * FROM produit")
    produits = cursor.fetchall()

    cursor.execute("SELECT * FROM annonce")
    annonces = cursor.fetchall()

    cursor.execute("SELECT * FROM image")
    images = cursor.fetchall()

    # جلب الإعلانات المعلقة فقط (التي سعرها 0)
    cursor.execute("SELECT * FROM annonce WHERE prix = 0")
    demandes = cursor.fetchall()



    cursor.close()
    db.close()

    return render_template("dashboard.html",
                           users=users,
                           categories=categories,
                           produits=produits,
                           annonces=annonces,
                           images=images,
                           demandes=demandes,

                           )
# ─────────────────────────────────────────────
#  UTILISATEURS
# ─────────────────────────────────────────────

@app.route('/utilisateur')
def utilisateur():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM utilisateur")
    users = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('utilisateur.html',
                           users=users, )


@app.route('/add_user', methods=['GET', 'POST'])
@login_required
def add_user():
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)

    if request.method == 'POST':
        try:
            nom = request.form.get('nom')
            email = request.form.get('email')
            password = request.form.get('password')
            role = request.form.get('role')

            cursor.execute("""
                INSERT INTO utilisateur (nom_user, email_user, mdp_user, role_user) 
                VALUES (%s, %s, %s, %s)
            """, (nom, email, password, role))

            db.commit()
            flash(f"✅ L'utilisateur {nom} a été ajouté !", "success")
            return redirect(url_for('add_user'))  # العودة لصفحة الإضافة بعد النجاح

        except Exception as e:
            db.rollback()
            print(f"Error: {e}")
            flash("❌ Erreur lors de l'ajout de l'utilisateur.", "danger")
            # هنا كان الخطأ! يجب أن تعيد استجابة حتى في حالة الخطأ
            return redirect(url_for('add_user'))

            # في حالة GET (عرض الصفحة لأول مرة)
    return render_template("add.html", section="utilisateur")



@app.route('/edit_user/<int:id>', methods=['GET', 'POST'])
def edit_user(id):
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        cursor.execute(
            "UPDATE utilisateur SET nom_user=%s, prenom_user=%s, Email_user=%s, mot_de_passe=%s, role=%s WHERE id_user=%s",
            (request.form['name'], request.form['prename'],
             request.form['email'], request.form['motpas'], request.form['role'], id)
        )
        db.commit()
        cursor.close()
        db.close()
        return redirect(url_for('utilisateur'))
    cursor.execute("SELECT * FROM utilisateur WHERE id_user=%s", (id,))
    user = cursor.fetchone()
    cursor.close()
    db.close()
    return render_template('edit.html', section="user", item=user)


@app.route('/delete_user/<int:id>')
def delete_user(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM utilisateur WHERE id_user=%s", (id,))
    db.commit()
    cursor.close()
    db.close()
    return redirect(url_for('utilisateur'))


# ─────────────────────────────────────────────
#  CATEGORIES
# ─────────────────────────────────────────────
@app.route('/categorie')
def categorie():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM categorie")
    categories = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('categorie.html',
                           categories=categories)


@app.route('/add_categorie', methods=['GET', 'POST'])
def add_categorie():
    if request.method == 'POST':
        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO categorie (nom_catg) VALUES (%s)",
            (request.form['nom_catg'],)
        )
        db.commit()
        cursor.close()
        db.close()
        return redirect(url_for('categorie'))
    return render_template("add.html", section="categorie")


@app.route('/edit_categorie/<int:id>', methods=['GET', 'POST'])
def edit_categorie(id):
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        cursor.execute(
            "UPDATE categorie SET nom_catg=%s WHERE id_catg=%s",
            (request.form['nom_catg'], id)
        )
        db.commit()
        cursor.close()
        db.close()
        return redirect(url_for('categorie'))
    cursor.execute("SELECT * FROM categorie WHERE id_catg=%s", (id,))
    item = cursor.fetchone()
    cursor.close()
    db.close()
    return render_template('edit.html', section="categorie", item=item)


@app.route('/delete_categorie/<int:id>')
def delete_categorie(id):
    db = get_db()
    cursor = db.cursor()
    # erreur
    cursor.execute("SELECT COUNT(*) FROM produit WHERE id_catg=%s", (id,))
    count = cursor.fetchone()[0]
    if count > 0:
        cursor.execute("SELECT * FROM categorie")
        categories = cursor.fetchall()
        cursor.close()
        db.close()
        error = f"Cette catégorie ne peut pas être supprimée car elle est liée à {count} Produit(s). Supprimez d'abord les produits.."
        return render_template('categorie.html', categories=categories, error=error)
    cursor.execute("DELETE FROM categorie WHERE id_catg=%s", (id,))
    db.commit()
    cursor.close()
    db.close()
    return redirect(url_for('categorie'))


# ─────────────────────────────────────────────
#  ANNONCES
# ─────────────────────────────────────────────

@app.route('/annonce')
def annonce():
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT id_ann,titre,desc_ann,prix, date_pub,nom_prod,nom_user  FROM annonce,produit,utilisateur WHERE produit.id_prod=annonce.id_prod AND annonce.id_user=utilisateur.id_user ")
    annonces = cursor.fetchall()

    cursor.close()
    db.close()
    return render_template('annonce.html',
                           annonces=annonces, )


@app.route('/add_annonce', methods=['GET', 'POST'])
@login_required
def add_annonce():
    db = get_db()
    # نستخدم DictCursor لضمان وصول المفاتيح بالأسماء للقالب
    cursor = db.cursor(pymysql.cursors.DictCursor)

    if request.method == 'POST':
        try:
            # استلام البيانات من النموذج
            titre = request.form.get('titre')
            description = request.form.get('description')
            id_prod = request.form.get('id_prod')

            # --- التعديل 1: استلام التاريخ من النموذج ---
            date_pub = request.form.get('date_pub')

            # السعر نضعه 0 ليكون "قيد الانتظار" للإدارة
            prix = 0

            # 1. إدخال الإعلان في قاعدة البيانات باستخدام التاريخ المختار
            cursor.execute("""
                INSERT INTO annonce (titre, desc_ann, prix, date_pub, id_prod, id_user)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (titre, description, prix, date_pub, id_prod, session['user_id']))

            id_ann = cursor.lastrowid

            # --- التعديل 2: معالجة رفع الصور المتعددة ---
            from werkzeug.utils import secure_filename
            import os

            # نستخدم getlist لاستلام مصفوفة من الصور
            files = request.files.getlist('image_annonce')
            upload_path = os.path.join('static', 'uploads')

            if not os.path.exists(upload_path):
                os.makedirs(upload_path)

            # حلقة تكرارية لحفظ كل صورة وربطها بقاعدة البيانات
            for file in files:
                if file and file.filename != '':
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(upload_path, filename))
                    # إدخال كل صورة لجدول الصور
                    cursor.execute("INSERT INTO image (url_img, id_ann) VALUES (%s, %s)", (filename, id_ann))

            db.commit()

            # الرسالة تظهر للمستخدم وهو لا يزال في صفحة الإضافة
            flash("✅ تم إرسال إعلانك بنجاح! هو الآن في انتظار مراجعة الإدارة.", "success")
            return redirect(url_for('add_annonce'))

        except Exception as e:
            db.rollback()
            print(f"Error: {e}")
            flash("❌ حدث خطأ أثناء إرسال الإعلان.", "danger")
            return redirect(url_for('add_annonce'))

    # جلب البيانات لملء القوائم (GET)
    cursor.execute("SELECT id_catg, nom_catg FROM categorie")
    categories = cursor.fetchall()

    # التأكد من جلب id_catg لعمل تصفية JavaScript
    cursor.execute("SELECT id_prod, nom_prod, id_catg FROM produit")
    produits = cursor.fetchall()

    return render_template("add.html",
                           section="annonce",
                           categories=categories,
                           produits=produits)


from werkzeug.utils import secure_filename
import os

@app.route('/edit_annonce/<int:id>', methods=['GET', 'POST'])
def edit_annonce(id):
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)

    if request.method == 'POST':
        try:
            titre = request.form.get('titre')
            description = request.form.get('description')
            date_pub = request.form.get('date')
            id_prod = request.form.get('id_prod')

            # ✅ التعديل: يرجع للأدمن (prix = 0)
            cursor.execute("""
                UPDATE annonce 
                SET titre=%s, desc_ann=%s, prix=0, date_pub=%s, id_prod=%s
                WHERE id_ann=%s
            """, (titre, description, date_pub, id_prod, id))

            # ───── معالجة الصورة ─────
            file = request.files.get('image')

            if file and file.filename != '':
                filename = secure_filename(file.filename)

                upload_path = os.path.join('static', 'uploads')
                if not os.path.exists(upload_path):
                    os.makedirs(upload_path)

                file.save(os.path.join(upload_path, filename))

                # تحقق إذا توجد صورة
                cursor.execute("SELECT * FROM image WHERE id_ann=%s", (id,))
                existing = cursor.fetchone()

                if existing:
                    # تحديث الصورة
                    cursor.execute("""
                        UPDATE image SET url_img=%s WHERE id_ann=%s
                    """, (filename, id))
                else:
                    # إدخال صورة جديدة
                    cursor.execute("""
                        INSERT INTO image (url_img, id_ann) VALUES (%s, %s)
                    """, (filename, id))

            db.commit()
            flash("✅ تم التعديل، الإعلان الآن في انتظار موافقة الأدمن", "success")
            return redirect(url_for('profile'))

        except Exception as e:
            db.rollback()
            print(e)
            flash("❌ Erreur", "danger")

    # ───── GET ─────
    cursor.execute("""
        SELECT a.*, i.url_img 
        FROM annonce a
        LEFT JOIN image i ON a.id_ann = i.id_ann
        WHERE a.id_ann=%s
    """, (id,))
    item = cursor.fetchone()

    cursor.execute("SELECT id_prod, nom_prod FROM produit")
    produits = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("edit.html",
                           item=item,
                           produits=produits,
                           section="annonce")
@app.route('/delete_annonce/<int:id>')
def delete_annonce(id):
    db = get_db()
    cursor = db.cursor()

    # حذف الصور أولاً
    cursor.execute("DELETE FROM image WHERE id_ann=%s", (id,))

    # حذف الإعلان
    cursor.execute("DELETE FROM annonce WHERE id_ann=%s", (id,))

    db.commit()
    cursor.close()
    db.close()

    flash("✅ تم حذف الإعلان بنجاح", "success")
    return redirect(url_for('profile'))




# ─────────────────────────────────────────────
#  PRODUITS
# ─────────────────────────────────────────────

@app.route('/produit')
def produit():
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT id_prod, nom_prod, marque, desc_prod, nom_catg FROM produit, categorie WHERE produit.id_catg=categorie.id_catg")
    produits = cursor.fetchall()

    cursor.close()
    db.close()
    return render_template('produit.html',
                           produits=produits, )


@app.route('/add_produit', methods=['GET', 'POST'])
@login_required
def add_produit():
    if request.method == 'POST':
        db = get_db()
        cursor = db.cursor()
        try:
            # الآن بعد إضافة العمود في MySQL، هذا الاستعلام سيعمل بنجاح
            cursor.execute(
                "INSERT INTO produit (nom_prod, marque, desc_prod, id_catg, statut) VALUES (%s, %s, %s, %s, %s)",
                (request.form['nom_prod'],
                 request.form['marque'],
                 request.form['desc_prod'],
                 request.form['id_catg'],
                 'en_attente')  # القيمة الافتراضية للحالة
            )
            db.commit()
            flash("✅ Produit ajouté et en attente de validation", "success")
        except Exception as e:
            db.rollback()
            print(f"Erreur SQL: {e}")
            flash("❌ Erreur lors de l'ajout", "danger")
        finally:
            cursor.close()
            db.close()

        return redirect(url_for('produit'))

    # منطق الـ GET لجلب الأصناف وعرض الصفحة
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM categorie")
    categories = cursor.fetchall()
    cursor.close()
    db.close()

    return render_template("add.html", section="produit", categories=categories)




@app.route('/edit_produit/<int:id>', methods=['GET', 'POST'])
def edit_produit(id):
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        cursor.execute(
            "UPDATE produit SET nom_prod=%s, marque=%s, desc_prod=%s, id_catg=%s WHERE id_prod=%s",
            (request.form['nom_prod'], request.form['marque'],
             request.form['desc_prod'], request.form['id_catg'], id)
        )
        db.commit()
        cursor.close()
        db.close()
        return redirect(url_for('produit'))
    cursor.execute("SELECT * FROM produit WHERE id_prod=%s", (id,))
    item = cursor.fetchone()
    cursor.execute("SELECT * FROM categorie")
    categories = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('edit.html', section="produit", item=item, categories=categories)


@app.route('/delete_produit/<int:id>')
def delete_produit(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM produit WHERE id_prod=%s", (id,))
    db.commit()
    cursor.close()
    db.close()
    return redirect(url_for('produit'))


# ─────────────────────────────────────────────
#  IMAGES
# ─────────────────────────────────────────────
@app.route('/image')
def image():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT id_img,url_img , titre FROM image,annonce WHERE image.id_ann=annonce.id_ann")
    images = cursor.fetchall()

    cursor.close()
    db.close()
    return render_template('image.html',
                           images=images)


@app.route('/add_image', methods=['GET', 'POST'])
@login_required
def add_image():
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)

    if request.method == 'POST':
        try:
            id_ann = request.form.get('id_ann')
            files = request.files.getlist('images[]')

            from werkzeug.utils import secure_filename
            import os

            upload_path = os.path.join('static', 'uploads')
            if not os.path.exists(upload_path):
                os.makedirs(upload_path)

            for file in files:
                if file and file.filename != '':
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(upload_path, filename))
                    cursor.execute("INSERT INTO image (url_img, id_ann) VALUES (%s, %s)", (filename, id_ann))

            db.commit()
            flash("✅ Images ajoutées avec succès !", "success")
            return redirect(url_for('add_image'))

        except Exception as e:
            db.rollback()
            print(f"Error: {e}")
            flash("❌ Erreur lors du téléchargement.", "danger")
            return redirect(url_for('add_image'))  # العودة للصفحة في حالة الخطأ

    # جلب الإعلانات لعرضها في القائمة
    cursor.execute("SELECT id_ann, titre FROM annonce")
    annonces = cursor.fetchall()
    return render_template("add.html", section="image", annonces=annonces)




@app.route('/edit_image/<int:id>', methods=['GET', 'POST'])
def edit_image(id):
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        cursor.execute(
            "UPDATE image SET url_img=%s, id_ann=%s WHERE id_img=%s",
            (request.form['url'], request.form['id_ann'], id)
        )
        db.commit()
        cursor.close()
        db.close()
        return redirect(url_for('image'))
    cursor.execute("SELECT * FROM image WHERE id_img=%s", (id,))
    item = cursor.fetchone()
    cursor.execute("SELECT * FROM annonce")
    annonces = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('edit.html', section="image", item=item, annonces=annonces)



@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        nom      = request.form['nom']
        prenom   = request.form['prenom']
        email    = request.form['email']
        password = request.form['password']
        confirm  = request.form['confirm']

        # ✅ Vérifier que les mots de passe correspondent
        if password != confirm:
            flash('Les mots de passe ne correspondent pas', 'error')
            return render_template('signup.html')

        db = get_db()
        cursor = db.cursor()

        # ✅ Vérifier si l'email existe déjà
        cursor.execute("SELECT * FROM utilisateur WHERE Email_user=%s", (email,))
        existing = cursor.fetchone()

        if existing:
            flash('Cet email est déjà utilisé', 'error')
            cursor.close()
            db.close()
            return render_template('signup.html')

        # ✅ Hasher le mot de passe
        from werkzeug.security import generate_password_hash
        hashed = generate_password_hash(password)

        # ✅ Insérer le nouvel utilisateur
        cursor.execute("""
            INSERT INTO utilisateur (nom_user, prenom_user, Email_user, mot_de_passe, role)
            VALUES (%s, %s, %s, %s, %s)
        """, (nom, prenom, email, hashed, 'utilisateur'))

        db.commit()
        cursor.close()
        db.close()

        flash('Compte créé avec succès ! Connectez-vous.', 'success')
        return redirect(url_for('login'))

    return render_template('signup.html')




 # تأكد من وجود هذا الاستيراد في أعلى الملف

@app.route('/')
def user_dashboard():
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)

    page = request.args.get('page', 1, type=int)
    per_page = 9
    offset = (page - 1) * per_page

    cursor.execute("SELECT * FROM categorie")
    categories = cursor.fetchall()
    cursor.execute("SELECT id_prod, nom_prod FROM produit")
    all_products = cursor.fetchall()

    cat_id = request.args.get('category')
    prod_id = request.args.get('product')
    max_price = request.args.get('max_price')

    # ✅ query_base معرّف هنا أولاً
    query_base = """
        FROM annonce a 
        JOIN produit p ON a.id_prod = p.id_prod 
        JOIN utilisateur u ON a.id_user = u.id_user 
        LEFT JOIN image i ON a.id_ann = i.id_ann 
        WHERE a.prix > 0
    """

    params = []
    condition = ""
    if cat_id:
        condition += " AND p.id_catg = %s"
        params.append(cat_id)
    if prod_id:
        condition += " AND a.id_prod = %s"
        params.append(prod_id)
    if max_price:
        condition += " AND a.prix <= %s"
        params.append(max_price)

    cursor.execute("SELECT COUNT(*) as total " + query_base + condition, params)
    total_result = cursor.fetchone()
    total_ads = total_result['total']
    total_pages = math.ceil(total_ads / per_page) if total_ads > 0 else 1

    # ✅ query_final صحيح بدون CASE
    query_final = "SELECT a.*, p.nom_prod, p.marque, u.nom_user, i.url_img " + query_base + condition
    query_final += " ORDER BY a.date_pub DESC LIMIT %s OFFSET %s"

    final_params = params + [per_page, offset]
    cursor.execute(query_final, final_params)
    all_annonces = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template('user_dashboard.html',
                           all_annonces=all_annonces,
                           categories=categories,
                           all_products=all_products,
                           page=page,
                           total_pages=total_pages,
                           filters={'category': cat_id, 'product': prod_id, 'max_price': max_price})

@app.route('/user/proposer_annonce', methods=['GET', 'POST'])
@login_required  # هذا السطر هو "الحارس" الذي سيرسلهم للـ Login فقط إذا حاولوا الدخول هنا
def proposer_annonce():
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)

    if request.method == 'POST':
        try:
            titre = request.form.get('titre')
            desc = request.form.get('description')
            prix = request.form.get('prix', 0)
            id_prod = request.form.get('id_prod')
            id_user = session.get('user_id') # نأخذ الآيدي من الجلسة (لأنه مسجل دخول حتماً هنا)

            # معالجة الصورة
            file = request.files.get('image_annonce')
            filename = ""
            if file and file.filename != '':
                from werkzeug.utils import secure_filename
                import os
                filename = secure_filename(file.filename)
                upload_path = os.path.join(app.root_path, 'static/uploads')
                if not os.path.exists(upload_path):
                    os.makedirs(upload_path)
                file.save(os.path.join(upload_path, filename))

            # إدخال الإعلان
            cursor.execute("""
                INSERT INTO annonce (titre, desc_ann, prix, date_pub, id_prod, id_user, statut)
                VALUES (%s, %s, %s, NOW(), %s, %s, 'en_attente')
            """, (titre, desc, prix, id_prod, id_user))

            id_ann = cursor.lastrowid
            if filename and id_ann:
                cursor.execute("INSERT INTO image (url_img, id_ann) VALUES (%s, %s)", (filename, id_ann))

            db.commit()
            flash("⏳ Votre annonce a été envoyée ! Elle sera visible après validation.", "success")
            return redirect(url_for('user_dashboard'))

        except Exception as e:
            db.rollback()
            print(f"Error: {e}")
            flash("❌ Une erreur est survenue.", "danger")
            return redirect(url_for('proposer_annonce'))

    # لعملية العرض (GET)
    cursor.execute("SELECT * FROM categorie")
    categories = cursor.fetchall()

    cursor.execute("SELECT id_prod, nom_prod, id_catg FROM produit")
    produits = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template('add.html', section="annonce", produits=produits, categories=categories)

@app.route('/admin/validation')
@login_required
def admin_validation():
    if session.get('user_role') != 'admin':
        return redirect(url_for('user_dashboard'))

    db = get_db()
    # نستخدم الكورسر العادي ليتوافق مع فهرسة d[0], d[1].. في قالب HTML
    cursor = db.cursor()

    # جلب الإعلانات التي سعرها 0 (بانتظار الموافقة)
    # الترتيب: 0:id_ann, 1:titre, 2:prix, 3:nom_user, 4:nom_prod
    cursor.execute("""
        SELECT a.id_ann, a.titre, a.prix, u.nom_user, p.nom_prod 
        FROM annonce a
        JOIN utilisateur u ON a.id_user = u.id_user
        JOIN produit p ON a.id_prod = p.id_prod
        WHERE a.prix = 0 OR a.prix IS NULL
    """)
    demandes = cursor.fetchall()

    cursor.close()
    return render_template('admin_validation.html', demandes=demandes)

# --- دالة قبول الإعلان ---
@app.route('/admin/approve_annonce/<int:id>')
@login_required
def approve_annonce(id):
    # التحقق من صلاحيات الإدمن
    if session.get('user_role') != 'admin':
        flash("Accès refusé !", "danger")
        return redirect(url_for('user_dashboard'))

    db = get_db()
    cursor = db.cursor()

    try:
        # نقوم بتحديث الإعلان.
        # إذا كنت تريد من الإدمن إدخال سعر محدد، يمكنك تغيير المنطق هنا.
        # حالياً، سنقوم باعتماد السعر الذي أدخله المستخدم (إذا كان > 0)
        # أو وضعه 1 كحد أدنى ليظهر في قائمة المنتجات العامة ويختفي من طلبات الإدارة.

        cursor.execute("""
            UPDATE annonce 
            SET prix = CASE 
                WHEN prix <= 0 THEN 1 
                ELSE prix 
            END 
            WHERE id_ann = %s
        """, (id,))

        db.commit()
        flash("✅ L'annonce a été validée وستظهر الآن للمستخدمين.", "success")

    except Exception as e:
        db.rollback()
        print(f"Erreur Validation: {e}")
        flash("❌ Erreur lors de la validation.", "danger")
    finally:
        cursor.close()
        db.close()

    return redirect(url_for('admin_validation'))

# --- دالة رفض الإعلان (لضمان اكتمال الربط) ---
@app.route('/admin/reject_annonce/<int:id>')
@login_required
def reject_annonce(id):
    if session.get('user_role') != 'admin':
        return redirect(url_for('user_dashboard'))

    db = get_db()
    cursor = db.cursor()
    try:
        # 1. حذف الصور المرتبطة بالإعلان أولاً لفك الارتباط
        cursor.execute("DELETE FROM image WHERE id_ann = %s", (id,))

        # 2. الآن يمكنك حذف الإعلان بأمان
        cursor.execute("DELETE FROM annonce WHERE id_ann = %s", (id,))

        db.commit()
        flash("✅ L'annonce et ses images ont été supprimées.", "success")
    except Exception as e:
        db.rollback()
        print(f"Erreur lors de la suppression : {e}")
        flash("❌ Erreur lors de la suppression de l'annonce.", "danger")
    finally:
        cursor.close()
        db.close()

    return redirect(url_for('admin_validation'))


@app.route('/product/<int:id_prod>')
def product_details(id_prod):
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)
    try:
        # جلب بيانات المنتج الأساسية
        cursor.execute("""
            SELECT p.*, c.nom_catg 
            FROM produit p 
            JOIN categorie c ON p.id_catg = c.id_catg 
            WHERE p.id_prod = %s
        """, (id_prod,))
        produit = cursor.fetchone()

        if not produit:
            abort(404)

        # جلب الإعلانات - قمت بحذف u.telephone_user لتجنب الخطأ
        # تأكد من مراجعة اسم عمود الهاتف في قاعدة بياناتك لاحقاً
        query = """
            SELECT a.*, u.nom_user, u.prenom_user, u.email_user, i.url_img
            FROM annonce a
            JOIN utilisateur u ON a.id_user = u.id_user
            LEFT JOIN image i ON a.id_ann = i.id_ann
            WHERE a.id_prod = %s
            ORDER BY a.prix ASC
        """
        cursor.execute(query, (id_prod,))
        annonces = cursor.fetchall()

        return render_template('product_details.html', produit=produit, annonces=annonces)
    except Exception as e:
        print(f"Erreur SQL: {e}")
        return "Erreur interne du serveur", 500
    finally:
        cursor.close()
        db.close()


@app.route('/profile')
@login_required
def profile():
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)
    # جلب إعلانات المستخدم فقط
    cursor.execute("""
        SELECT a.*, p.nom_prod, i.url_img 
        FROM annonce a 
        JOIN produit p ON a.id_prod = p.id_prod 
        LEFT JOIN image i ON a.id_ann = i.id_ann
        WHERE a.id_user = %s
    """, (session['user_id'],))
    user_ads = cursor.fetchall()
    return render_template('profile.html', user_ads=user_ads)




if __name__ == '__main__':
    app.run(debug=True )