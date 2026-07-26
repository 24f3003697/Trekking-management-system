from flask import Flask, render_template, request, redirect, url_for, flash, session
from model import db, User, Booking, Staff, Trek
from functools import wraps
from datetime import datetime
from app import app

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login_post():
    email = request.form.get('email')
    password = request.form.get('password')
    mail = User.query.filter_by(email=email).first()
    if not mail:
        flash('Please check your login details and try again',"danger")
        return redirect(url_for('login'))
    
    if not mail.check_password(password):
        flash('Incorrect password',"danger")
        return redirect(url_for('login'))
    # if User.is_blacklist:
    #     flash("Your account has been blacklisted.", "danger")
    #     return redirect(url_for("login"))
    #login sucessful
    session['user_id'] = mail.id
    session['role'] = mail.role
    flash('login successful', "success")

    if mail.role == "admin":
        return redirect(url_for('dashboard'))
    return redirect(url_for('index'))


# for register post
@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def register_post():
    name=request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')
    phone=request.form.get('phone_number')
    gender=request.form.get('gender')
    role=request.form.get('register_as')
    cfd_password = request.form.get('password')

    if name == "" or email== "" or password=="" or role=="":
        flash('please fill all the details',"info")
        return redirect(url_for('register'))

    if User.query.filter_by(name=name).first():
        flash('User already exist',"warning")
        return redirect(url_for('register'))
    user = User(name=name, email=email, phone_number=phone, gender=gender, role=role)
    user.password(password=password)
    db.session.add(user)
    db.session.commit()
    flash('user successfully registered', 'success')
    return redirect(url_for('login'))

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first.', 'warning')
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get('role') != 'admin':
            flash('Please login first.', 'danger')
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated



@app.route('/admin/dashboard')
@login_required
@admin_required
def dashboard():
    stats = {    
        'total_treks' : Trek.query.count(),
        'total_users' : User.query.filter_by(role="user").count(),
        'total_staff' : User.query.filter_by(role="staff").count(),

        'total_bookings' : Booking.query.count()
    }
    recent_bookings = Booking.query.order_by(Booking.id).all()

    return render_template('/admin/dashboard.html', stats=stats, recent_bookings=recent_bookings)

# Trek CRUD 
@app.route('/admin/treks')
@login_required
@admin_required
def admin_treks():
    treks = Trek.query.all()
    staff_members = Staff.query.all()
    return render_template('admin/manage_treks.html', treks=treks, staff_members=staff_members)

@app.route('/admin/treks/new')
@login_required
@admin_required
def new_trek():
    return render_template('admin/add_trek.html')

@app.route('/admin/trek/add', methods=['GET','POST'])
@login_required
@admin_required
def add_trek():
    if request.method == 'POST':
        name = request.form.get('name')
        location = request.form.get('location')
        duration = request.form.get('duration')
        price = request.form.get('price')
        difficulty_level= request.form.get('difficulty_level')
        start_date = request.form.get('start_date')
        end_date = request.form.get('end_date')
        staff_id =request.form.get('staff_id')
        slots = request.form.get('slots')
        status=request.form.get('status')

        if name == "" or location=="" or duration=="" or price == "":
            falsh("Please fill all the required fields", 'warning')
            return redirect(url_for('admin_treks'))
        trek = Trek(
            name=name,
            location=location,
            duration=int(duration),
            price=int(price),
            difficulty_level= difficulty_level,
            start_date=datetime.strptime(start_date, "%Y-%m-%d") if start_date else None,
            end_date=datetime.strptime(end_date, "%Y-%m-%d") if end_date else None,
            staff_id = int(staff_id) if staff_id else None,
            slots = slots,
            status=status
        )

        db.session.add(trek)
        db.session.commit()
        flash('Trek added successfully', 'success')
        return redirect(url_for('admin_treks'))
    
    return redirect(url_for('admin_treks'))

@app.route('/admin/trek/edit/<int:trek_id>', methods=['GET','POST'])
@login_required
@admin_required
def edit_trek(trek_id):
    trek=Trek.query.get_or_404(trek_id)

    if request.method=='POST':
        trek.name=request.form.get('name')
        trek.location=request.form.get('location')
        trek.duration = int(request.form.get('duration'))
        trek.price= int(request.form.get('price'))
        trek.difficulty_level = request.form.get('difficulty_level')
        trek.start_date = datetime.strptime(request.form.get('start_date'), "%Y-%m-%d") if request.form.get('start_date') else None
        trek.end_date = datetime.strptime(request.form.get('end_date'), "%Y-%m-%d") if request.form.get('end_date') else None
        trek.staff_id = int(request.form.get('staff_id')) if request.form.get('staff_id') else None
        trek.slots = request.form.get('slots')
        
        db.session.commit()
        flash('Trek updated successfully', 'success')
        return redirect(url_for('admin_treks'))

    return render_template('admin/edit_trek.html', trek=trek)

@app.route('/admin/trek/delete/<int:trek_id>', methods=['POST'])
@login_required
@admin_required
def delete_trek(trek_id):
    trek= Trek.query.get_or_404(trek_id)
    if trek.booking:
        flash("Cannot delete this trek because bookings exist.",'info')
        return redirect(url_for("admin_treks"))
    else:
        db.session.delete(trek)
        db.session.commit()
        flash('Trek delete successfully', 'info')
        return redirect(url_for('admin_treks'))

# STAFF MANAGE 

@app.route('/admin/staff')
@login_required
@admin_required
def admin_staff():
    staff_list = db.session.query(User, Staff).join(
        Staff, User.id == Staff.user_id
    ).all()
    return render_template('admin/manage_staff.html', staff_list=staff_list)

@app.route('/admin/staff/approve/<int:user_id>')
@login_required
@admin_required
def approve_staff(user_id):

    profile = Staff.query.filter_by(user_id=user_id).first()
    if profile:
        profile.approval_status = 'Approved'
        db.session.commit()
        flash('Staff approved!', 'success')
    return redirect(url_for('admin_staff'))

@app.route('/admin/staff/reject/<int:user_id>')
@login_required
@admin_required
def reject_staff(user_id):

    staff = Staff.query.filter_by(user_id=user_id).first()

    if staff:

        staff.approval_status = "Rejected"

        db.session.commit()

        flash("Staff rejected.", "danger")

    return redirect(url_for('admin_staff'))


# @app.route('/admin/trek/assign/<int:trek_id>', methods=['GET', 'POST'])
# @login_required
# @admin_required
# def assign_staff(trek_id):
#     trek = Trek.query.get_or_404(trek_id)
#     approved_staff =db.session.query(User).join(Staff).filter(
#         User.role== 'staff',
#         Staff.approval_status == 'Approved'
#     ).all()


#     if request.method== 'POST':
#         staff_id = request.form.get('staff_id')
#         trek.assigned_staff_id = int(staff_id) if staff_id else None
#         trek.status ='approved'
#         db.session.commit()
#         flash('Staff assigned and trek approved!', 'success')
#         return redirect('/admin/treks')

#     return render_template('admin/assign_staff.html', trek=trek, staff_list=approved_staff)

# #  search bar
@app.route('/admin/search')
@login_required
@admin_required
def admin_search():
    q = request.args.get("q", "").strip()

    if q.isdigit():
        treks = Trek.query.filter(
            (Trek.name.contains(q)) |
            (Trek.trek_id == int(q))
        ).all()
    else:
        treks = Trek.query.filter(
            Trek.name.contains(q)
        ).all()

    return render_template("admin/manage_treks.html", treks=treks, q=q)

@app.route('/admin/staff/add',methods=['GET','POST'])
@login_required
@admin_required

def add_staff():
    if request.method=="POST":
        name=request.form.get('name')
        email=request.form.get('email')
        password= request.form.get('password')
        gender = request.form.get('gender')
        phone = request.form.get('phone')
        experience = request.form.get('experience')

        exist = User.query.filter_by(email=email).first()

        if exist:
            flash("Email already exist.", 'danger')
            return redirect(url_for('admin_staff'))
        #create user
        user = User(
            name=name,
            email=email,
            gender=gender,
            phone_number=phone,
            role="staff"
        )

        user.password(password=password)
        db.session.add(user)
        db.session.commit()

#Create staff profile
        staff= Staff(
            user_id = user.id,
            email=email,
            phone=phone,
            year_of_experience = experience,
            approval_status="Approved"
        )
        db.session.add(staff)
        db.session.commit()

        flash("Staff added successfully","info")
        return redirect(url_for('admin_staff'))
    return render_template("admin/add_staff.html")

@app.route('/admin/staff/new')
@login_required
@admin_required
def new_staff():
    return render_template('admin/add_staff.html')


# User manage
@app.route('/admin/users')
@login_required
@admin_required
def admin_user():
    search=request.args.get('search',"")
    users=User.query.filter(User.role=='user')

    if search:

        if search.isdigit():

            users = users.filter(User.id == int(search))

        else:

            users = users.filter(
                User.name.ilike(f"%{search}%")
            )


    users = users.order_by(User.id).all()

    return render_template(
        "admin/manage_user.html",
        users=users,
        search=search
    )

@app.route("/admin/manage_user/<int:id>/blacklist")
@admin_required
def blacklist(id):
    user=User.query.get_or_404(id)
    user.is_blacklist= True
    db.session.commit()
    flash("User blacklist successfully","success")
    return redirect(url_for('admin_user'))

@app.route("/admin/manage_user/<int:id>/unblacklist")
@admin_required
def unblacklist(id):
    user=User.query.get_or_404(id)
    user.is_blacklist = False
    db.session.commit()
    flash("Unblacklist successfully", "success")
    return redirect(url_for("admin_user"))






