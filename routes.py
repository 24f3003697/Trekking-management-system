from flask import Flask, render_template, request, redirect, url_for, flash, session
from model import db, User, Booking, Staff, Trek
from functools import wraps
from datetime import datetime
from app import app


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first.', 'warning')
            return redirect(url_for('login'))
        if session.get('role') != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated


def staff_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first.', 'warning')
            return redirect(url_for('login'))
        if session.get('role') != 'staff':
            flash('Staff access required.', 'danger')
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated

#Login
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('home'))
    return render_template('index.html')

@app.route('/home')
@login_required
def home():
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        mail = User.query.filter_by(email=email).first()
        if not mail:
            flash('Please check your login details and try again',"danger")
            return redirect(url_for('login'))
        
        #password
        if not mail.check_password(password):
            flash('Incorrect password',"danger")
            return redirect(url_for('login'))
        if mail.is_blacklist:
            flash('Your account has been blacklisted.', 'danger')
            return redirect(url_for('login'))
            
        if mail.role == 'staff':
            profile = Staff.query.filter_by(user_id=mail.id).first()
            if not profile or profile.approval_status != 'Approved':
                flash('Pending ADMIN approval', 'warning')
                return redirect(url_for('login'))

        # Login successful
        session['user_id'] = mail.id
        session['role'] = mail.role
        flash('login successful', "success")

        if mail.role == 'admin':
            return redirect(url_for('dashboard'))
        elif mail.role == 'staff':
            return redirect(url_for('staff_dashboard'))
        else:
            return redirect(url_for('user_dashboard'))
        
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

# Register logic
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        phone = request.form.get('phone_number')
        gender = request.form.get('gender')
        role = request.form.get('register_as')
        cfd_password = request.form.get('confirm_password')

        if name == "" or email == "" or password == "" or role == "" or gender=="" or phone=="":
            flash('please fill all the details',"info")
            return redirect(url_for('register'))

        if role not in ['user', 'staff']:
            flash('Invalid role selected.', 'danger')
            return redirect(url_for('register'))

        if password != cfd_password:
            flash('Passwords do not match.', "danger")
            return redirect(url_for('register'))

        if User.query.filter_by(email=email).first():
            flash('Email already registered.', "warning")
            return redirect(url_for('register'))

        user = User(name=name, email=email, phone_number=phone, gender=gender, role=role)
        user.password(password=password)
        db.session.add(user)
        db.session.commit()
        
        if role == 'staff':
            staff = Staff(user_id=user.id)
            db.session.add(staff)
            db.session.commit()
            
        flash('user successfully registered', 'success')
        return redirect(url_for('login'))
        
    return render_template('register.html')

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
    recent_bookings = Booking.query.order_by(Booking.date_of_booking.desc()).limit(5).all()

    return render_template('/admin/dashboard.html', stats=stats, recent_bookings=recent_bookings)

# Admin_Trek Management
@app.route('/admin/treks')
@login_required
@admin_required
def admin_treks():
    treks = Trek.query.all()
    staff_members = Staff.query.all()
    return render_template('admin/manage_treks.html', treks=treks, staff_members=staff_members)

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
        slots = request.form.get('slots')
        status=request.form.get('status')


        # Parse dates first to allow proper type comparison in database query
        start_date_dt = datetime.strptime(start_date, "%Y-%m-%d") if start_date else None
        end_date_dt = datetime.strptime(end_date, "%Y-%m-%d") if end_date else None

        if not name or not location or not duration or not price:
            flash("Please fill all the required fields", 'warning')
            return redirect(url_for('add_trek'))

        if Trek.query.filter_by(name=name, start_date=start_date_dt).first():
            flash('Trek already exit for the date', "warning")
            return redirect(url_for('add_trek'))

        trek = Trek(
            name=name,
            location=location,
            duration=int(duration),
            price=int(price),
            difficulty_level=difficulty_level,
            start_date=start_date_dt,
            end_date=end_date_dt,
            slots=int(slots) if slots else 0,
            status=status
        )

        db.session.add(trek)
        db.session.commit()
        flash('Trek added successfully', 'success')
        return redirect(url_for('add_trek'))
    
    return render_template('admin/add_trek.html')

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
        slots_val = request.form.get('slots')
        trek.slots = int(slots_val) if slots_val else 0
        status_val = request.form.get('status')
        if status_val:
            trek.status = status_val
        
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
        for booking in trek.booking:
            db.session.delete(booking)
            
    db.session.delete(trek)
    db.session.commit()
    flash('Trek deleted successfully', 'info')
    return redirect(url_for('admin_treks'))

# Admin_staff Management

@app.route('/admin/staff')
@login_required
@admin_required
def admin_staff():
    staff_list = User.query.filter_by(role='staff').order_by(User.id).all()
    return render_template('admin/manage_staff.html', staff_list=staff_list)

@app.route('/admin/staff/approve/<int:user_id>',methods=['POST'])
@login_required
@admin_required
def approve_staff(user_id):
    user = User.query.get(user_id)
    if user and user.is_blacklist:
        flash("Cannot approve a blacklisted staff member.", "danger")
        return redirect(url_for('admin_staff'))

    profile = Staff.query.filter_by(user_id=user_id).first()
    if profile:
        profile.approval_status = 'Approved'
    else:
        profile = Staff(user_id=user_id, approval_status='Approved')
        db.session.add(profile)
        
    db.session.commit()
    flash('Staff approved!', 'success')
    return redirect(url_for('admin_staff'))

@app.route('/admin/staff/reject/<int:user_id>',methods=['POST'])
@login_required
@admin_required  
def reject_staff(user_id):
    user = User.query.get(user_id)
    if user and user.is_blacklist:
        flash("Cannot Reject a blacklisted staff member.", "danger")
        return redirect(url_for('admin_staff'))
    staff = Staff.query.filter_by(user_id=user_id).first()

    if staff:
        staff.approval_status = "Rejected"
    else:
        staff = Staff(user_id=user_id, approval_status="Rejected")
        db.session.add(staff)

    db.session.commit()
    flash("Staff rejected.", "danger")

    return redirect(url_for('admin_staff'))


@app.route('/admin/trek/assign/<int:trek_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def assign_staff(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    approved_staff=Staff.query.filter_by(approval_status="Approved").all()

    if request.method== 'POST':
        staff_id = request.form.get('staff_id')
        trek.assigned_staff_id = int(staff_id) if staff_id else None
        trek.status ='Open'
        db.session.commit()
        flash('Staff assigned and trek updated!', 'success')
        return redirect('/admin/treks')

    return render_template('admin/assign_staff.html', trek=trek, staff_list=approved_staff)

# Search treks
@app.route('/admin/search')
@login_required
@admin_required
def admin_search():
    q = request.args.get("q", "").strip()
    
    treks = []
    staff_list = []
    users = []

    if q:
        if q.isdigit():
            treks = Trek.query.filter((Trek.name.contains(q)) | (Trek.trek_id == int(q))).all()
            staff_list = User.query.filter(User.role == 'staff', (User.id == int(q)) | (User.name.ilike(f"%{q}%"))).order_by(User.id).all()
            users = User.query.filter(User.role == 'user', (User.id == int(q)) | (User.name.ilike(f"%{q}%"))).order_by(User.id).all()
        else:
            treks = Trek.query.filter(Trek.name.contains(q)).all()
            staff_list = User.query.filter(User.role == 'staff', User.name.ilike(f"%{q}%")).order_by(User.id).all()
            users = User.query.filter(User.role == 'user', User.name.ilike(f"%{q}%")).order_by(User.id).all()

    return render_template("admin/search_results.html", treks=treks, staff_list=staff_list, users=users, q=q)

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
            flash("Staff already exist.", 'danger')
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

        staff= Staff(
            user_id = user.id,
            year_of_experience = experience,
            approval_status="Approved"
        )
        db.session.add(staff)
        db.session.commit()

        flash("Staff added successfully","info")
        return redirect(url_for('admin_staff'))
    return render_template("admin/add_staff.html")

# User Management
@app.route('/admin/users')
@login_required
@admin_required
def admin_user():
    users = User.query.filter(User.role=='user').order_by(User.id).all()
    return render_template("admin/manage_user.html", users=users)

@app.route("/admin/manage_user/<int:id>/blacklist",methods=['POST'])
@admin_required
def blacklist(id):
    user=User.query.get_or_404(id)
    user.is_blacklist= True
    db.session.commit()
    flash("User blacklist successfully","success")
    if user.role == 'staff':
        return redirect(url_for('admin_staff'))
    return redirect(url_for('admin_user'))

@app.route("/admin/manage_user/<int:id>/unblacklist",methods=['POST'])
@admin_required
def unblacklist(id):
    user=User.query.get_or_404(id)
    user.is_blacklist = False
    db.session.commit()
    flash("Unblacklist successfully", "success")
    if user.role == 'staff':
        return redirect(url_for('admin_staff'))
    return redirect(url_for("admin_user"))

@app.route('/admin/bookings')
@login_required
@admin_required
def admin_bookings():
    bookings = Booking.query.order_by(Booking.date_of_booking.desc()).all()
    return render_template('admin/manage_bookings.html', bookings=bookings)

#                              Staff Dashboard

@app.route("/staff/dashboard")
@login_required
@staff_required
def staff_dashboard():
    staff=Staff.query.filter_by(user_id=session["user_id"]).first()
    treks=Trek.query.filter(Trek.assigned_staff_id==session["user_id"], Trek.status!="Completed").all()
    user = User.query.get(session["user_id"])
    
    total_trekkers = sum(trek.booked_slots() for trek in treks)
    
    return render_template(
        "staff/dashboard.html",
        staff=staff,
        treks=treks,
        user=user,
        total_trekkers=total_trekkers
    )

@app.route("/staff/trek/<int:trek_id>", methods=["GET", "POST"])
@login_required
@staff_required
def manage_trek(trek_id):
    trek=Trek.query.get_or_404(trek_id)
    
    # Ensure only assigned staff can manage their treks
    if trek.assigned_staff_id != session.get("user_id"):
        flash("You are not authorized to manage this trek.", "danger")
        return redirect(url_for("staff_dashboard"))
        
    if request.method == "POST":
        slots = request.form.get("slots")
        status = request.form.get("status")
        
        if slots:
            trek.slots = int(slots)
        if status:
            old_status = trek.status
            trek.status = status

            if status == "Ongoing" and old_status != "Ongoing":
                # Cascade: mark all Booked bookings for this trek as Ongoing
                booked = Booking.query.filter_by(trek_id=trek_id, status="Booked").all()
                for b in booked:
                    b.status = "Ongoing"

            elif status == "Completed":
                # Cascade: mark Booked + Ongoing bookings as Completed
                active = Booking.query.filter(
                    Booking.trek_id == trek_id,
                    Booking.status.in_(["Booked", "Ongoing"])
                ).all()
                for b in active:
                    b.status = "Completed"
            
        db.session.commit()
        flash("Trek updated successfully", "success")
        return redirect(url_for("manage_trek", trek_id=trek.trek_id))
        
    # Get all bookings (registered trekkers) for this trek
    bookings = Booking.query.filter_by(trek_id=trek_id).all()
        
    return render_template("staff/manage_trek.html", trek=trek,bookings=bookings)

@app.route('/staff/booking/<int:booking_id>/remove', methods=['POST'])
@login_required
@staff_required
def remove_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    trek_id = booking.trek_id
    
    # Ensure only assigned staff can manage their treks
    trek = Trek.query.get(trek_id)
    if trek.assigned_staff_id != session.get("user_id"):
        flash("You are not authorized to manage this trek.", "danger")
        return redirect(url_for("staff_dashboard"))
        
    db.session.delete(booking)
    db.session.commit()
    flash("Trekker booking removed successfully.", "success")
    return redirect(url_for('manage_trek', trek_id=trek_id))

@app.route('/staff/booking/<int:booking_id>/complete', methods=['POST'])
@login_required
@staff_required
def complete_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    trek_id = booking.trek_id
    
    # Ensure only assigned staff can manage their treks
    trek = Trek.query.get(trek_id)
    if trek.assigned_staff_id != session.get("user_id"):
        flash("You are not authorized to manage this trek.", "danger")
        return redirect(url_for("staff_dashboard"))
        
    booking.status = "Completed"
    db.session.commit()
    flash("Trekker marked as Completed.", "success")
    return redirect(url_for('manage_trek', trek_id=trek_id))

@app.route("/staff/profile", methods=["GET","POST"])
@login_required
@staff_required
def staff_profile():
    user = User.query.get(session["user_id"])
    staff = Staff.query.filter_by(user_id=session["user_id"]).first()
    
    if request.method == "POST":
        phone = request.form.get("phone")
        experience = request.form.get("experience")
        name=request.form.get('name')
        
        if name:
            user.name=name
        if phone:
            user.phone_number =phone
        if experience and staff:
            staff.year_of_experience = experience
            
        db.session.commit()
        flash("Profile updated successfully", "success")
        return redirect(url_for("staff_profile"))
        
    return render_template("staff/profile.html", user=user, staff=staff)

#                           User Dashboard

@app.route("/user/dashboard")
@login_required
def user_dashboard():
    user=User.query.get(session["user_id"])
    # trek IDs user already booked
    booked_trek_ids = [b.trek_id for b in Booking.query.filter_by(user_id=session["user_id"], status="Booked").all()]
    
    if booked_trek_ids:
        avail = Trek.query.filter(Trek.status.ilike("open"), Trek.start_date >= datetime.now(), ~Trek.trek_id.in_(booked_trek_ids)).all()
    else:
        avail = Trek.query.filter(Trek.status.ilike("open"), Trek.start_date >= datetime.now()).all()
    ongoing = Trek.query.filter(Trek.status.ilike("ongoing")).all()
    bookings = Booking.query.join(Trek).filter(
        Booking.user_id == session["user_id"],
        Booking.status == "Booked",
        Trek.status.notilike("completed")
    ).all()
    return render_template("user/dashboard.html", user=user, bookings=bookings, avail=avail, ongoing=ongoing)

@app.route("/user/active_bookings")
@login_required
def user_active_bookings():
    user = User.query.get(session["user_id"])
    bookings = Booking.query.join(Trek).filter(
        Booking.user_id == session["user_id"],
        Booking.status == "Booked",
        Trek.status.notilike("completed")
    ).all()
    return render_template("user/active_bookings.html", user=user, bookings=bookings)

@app.route("/user/history")
@login_required
def user_history():
    user = User.query.get(session["user_id"])
    history = Booking.query.filter_by(user_id=session["user_id"]).order_by(Booking.date_of_booking.desc()).all()
    return render_template("user/history.html", user=user, history=history)
 
@app.route('/user/book_cancel/<int:id>', methods=['POST'])
@login_required
def book_cancel_trek(id):
    action = request.form.get('action')
    trek = Trek.query.get_or_404(id)
    existing = Booking.query.filter_by(user_id=session["user_id"], trek_id=id).first()

    if action == "cancel":
        if existing and existing.status == "Booked":
            existing.status = "Cancelled"
            db.session.commit()
            flash("Trek cancelled successfully!", "success")
        else:
            flash("No active booking found to cancel.", "warning")
    else:
        if trek.remaining_slots() > 0:
            if existing and existing.status == "Booked":
                flash("You have already booked this trek.", "warning")
            elif existing:
                existing.status = "Booked"
                existing.date_of_booking = datetime.now()
                db.session.commit()
                flash("Trek booked successfully!", "success")
            else:
                booking = Booking(trek_id=id, user_id=session["user_id"], date_of_booking=datetime.now(), status="Booked")
                db.session.add(booking)
                db.session.commit()
                flash("Trek booked successfully!", "success")
        else:
            flash("Sorry, no slots available for this trek.", "danger")

    return redirect(url_for('user_dashboard'))

@app.route("/user/profile", methods=['GET','POST'])
@login_required
def user_profile():
    user = User.query.get(session["user_id"])
    
    if request.method == "POST":
        name=request.form.get("name")
        phone = request.form.get("phone")
        gender=request.form.get("gender")

        if name:
            user.name=name  
        if phone:
            user.phone_number =phone
        if gender:
            user.gender=gender   
        db.session.commit()
        flash("Profile updated successfully", "success")
        return redirect(url_for("user_profile"))
        
    return render_template("user/profile.html", user=user)

@app.route('/user/search')
def user_search():
    q = request.args.get("q", "").strip()
    
    treks = []
    duration = []
    difficultylevel = []
    location = []

    if q:
        if q.isdigit():
            duration = Trek.query.filter(Trek.duration==int(q), Trek.status.ilike("open"), Trek.start_date >= datetime.now()).all()
        else:
            treks = Trek.query.filter(Trek.name.ilike(f"%{q}%"), Trek.status.ilike("open"), Trek.start_date >= datetime.now()).all()
            location = Trek.query.filter(Trek.location.ilike(f"%{q}%"), Trek.status.ilike("open"), Trek.start_date >= datetime.now()).all()
            difficultylevel = Trek.query.filter(Trek.difficulty_level.ilike(f"%{q}%"), Trek.status.ilike("open"), Trek.start_date >= datetime.now()).all()
            

    return render_template("user/search_result.html", treks=treks,difficultylevel=difficultylevel,location=location, duration=duration, q=q)





