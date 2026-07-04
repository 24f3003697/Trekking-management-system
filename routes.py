from flask import Flask, render_template, request, redirect, url_for, flash
from model import db, User, Booking, Staff, Trek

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
    #login sucessful
    flash('login successful', "success")
    return redirect(url_for('index.html'))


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


@app.route('/admin/dashboard')
@login_required
@admin_required
def dashboard():
    return render_template('register.html')








    
