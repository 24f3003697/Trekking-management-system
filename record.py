from datetime import datetime

from model import Booking, Staff, Trek, User, db


def seed_database():
    if not User.query.filter_by(email ="admin123@gmail.com").first():
        admin = User(
            email= "admin123@gmail.com",
            name="admin",
            gender ="Female",
            phone_number="9971220000",
            role="admin",
        )

        admin.password("admin123")
        db.session.add(admin)
        db.session.commit()

    if Staff.query.first():
        return
    users = [
User(name="Rahul Sharma", email="rahul@gmail.com", gender="M", phone_number="9000000001", role="staff", is_blacklist=False),
User(name="Priya Singh", email="priya@gmail.com", gender="F", phone_number="9000000002", role="staff", is_blacklist=False),
User(name="Amit Kumar", email="amit@gmail.com", gender="M", phone_number="9000000003", role="staff", is_blacklist=False),
User(name="Sneha Patel", email="sneha@gmail.com", gender="F", phone_number="9000000004", role="staff", is_blacklist=False),
User(name="Rohan Mehta", email="rohan@gmail.com", gender="M", phone_number="9000000005", role="staff", is_blacklist=False),
User(name="Anjali Verma", email="anjali@gmail.com", gender="F", phone_number="9000000006", role="staff", is_blacklist=False),
User(name="Karan Joshi", email="karan@gmail.com", gender="M", phone_number="9000000007", role="staff", is_blacklist=False),
User(name="Pooja Gupta", email="pooja@gmail.com", gender="F", phone_number="9000000008", role="staff", is_blacklist=False),
User(name="Vikas Yadav", email="vikas@gmail.com", gender="M", phone_number="9000000009", role="staff", is_blacklist=False),
User(name="Meera Kapoor", email="meera@gmail.com", gender="F", phone_number="9000000010", role="staff", is_blacklist=False),
User(name="Arjun Nair", email="arjun@gmail.com", gender="M", phone_number="9000000011", role="user", is_blacklist=False),
User(name="Neha Sharma", email="neha@gmail.com", gender="F", phone_number="9000000012", role="user", is_blacklist=False),
User(name="Ritika Jain", email="ritika@gmail.com", gender="F", phone_number="9000000013", role="user", is_blacklist=False),
User(name="Sahil Gupta", email="sahil@gmail.com", gender="M", phone_number="9000000014", role="user", is_blacklist=False),
User(name="Neha Sharma", email="neha@gmail.com", gender="F", phone_number="9000000012", role="user", is_blacklist=True),
User(name="Ritika Jain", email="ritika@gmail.com", gender="F", phone_number="9000000013", role="user", is_blacklist=False),
User(name="Sahil Gupta", email="sahil@gmail.com", gender="M", phone_number="9000000014", role="user", is_blacklist=False),
User(name="Ankit Verma", email="ankit@gmail.com", gender="M", phone_number="9000000015", role="user", is_blacklist=False),
User(name="Simran Kaur", email="simran@gmail.com", gender="F", phone_number="9000000016", role="user", is_blacklist=False),
User(name="Harsh Patel", email="harsh@gmail.com", gender="M", phone_number="9000000017", role="user", is_blacklist=True),
User(name="Kavya Reddy", email="kavya@gmail.com", gender="F", phone_number="9000000018", role="user", is_blacklist=False),
User(name="Manish Yadav", email="manish@gmail.com", gender="M", phone_number="9000000019", role="user", is_blacklist=False),
User(name="Divya Kapoor", email="divya@gmail.com", gender="F", phone_number="9000000020", role="user", is_blacklist=False),
User(name="Nikhil Singh", email="nikhil@gmail.com", gender="M", phone_number="9000000021", role="user", is_blacklist=False),
User(name="Ayesha Khan", email="ayesha@gmail.com", gender="F", phone_number="9000000022", role="user", is_blacklist=False),
User(name="Arjun Nair", email="arjun@gmail.com", gender="M", phone_number="9000000011", role="user", is_blacklist=True),
User(name="Vivek Mishra", email="vivek@gmail.com", gender="M", phone_number="9000000023", role="user", is_blacklist=False),
User(name="Isha Mehta", email="isha@gmail.com", gender="F", phone_number="9000000024", role="user", is_blacklist=False),
User(name="Rohan Das", email="rohandas@gmail.com", gender="M", phone_number="9000000025", role="user", is_blacklist=False),
]

    for user in users:
        if not User.query.filter_by(email=user.email).first():
            user.password("123456")
            db.session.add(user)
    db.session.commit()

    staff_members =[
    Staff(user_id=2, year_of_experience="5", approval_status="Approved"),

    Staff(user_id=3, year_of_experience="4", approval_status="Reject"),

    Staff(user_id=4, year_of_experience="7", approval_status="Approved"),

    Staff(user_id=5, year_of_experience="3", approval_status="Approved"),

    Staff(user_id=6, year_of_experience="6", approval_status="Reject"),

    Staff(user_id=7, year_of_experience="8", approval_status="Approved"),

    Staff(user_id=8, year_of_experience="5", approval_status="Approved"),

    Staff(user_id=9, year_of_experience="2", approval_status="Approved"),

    Staff(user_id=10, year_of_experience="9", approval_status="Reject"),

    Staff(user_id=11, year_of_experience="4", approval_status="Approved"),

    ]
    db.session.add_all(staff_members)
    db.session.commit()

    # staff_by_trip = {staff.trip: staff.id for staff in Staff.query.all()}

    treks = [
    Trek(name="Kedarnath Trek", location="Uttarakhand", duration=6, price=12000, difficulty_level="Moderate", start_date=datetime(2026, 8, 10), end_date=datetime(2026, 8, 15), slots=30, status="Open", assigned_staff_id=2),

    Trek(name="Hampta Pass Trek", location="Himachal Pradesh", duration=5, price=9500, difficulty_level="Easy", start_date=datetime(2026, 8, 20), end_date=datetime(2026, 8, 24), slots=25, status="Open", assigned_staff_id=3),

    Trek(name="Valley of Flowers Trek", location="Uttarakhand", duration=4, price=8500, difficulty_level="Easy", start_date=datetime(2026, 9, 2), end_date=datetime(2026, 9, 5), slots=20, status="Open", assigned_staff_id=4),

    Trek(name="Triund Trek", location="Himachal Pradesh", duration=2, price=3500, difficulty_level="Easy", start_date=datetime(2026, 9, 12), end_date=datetime(2026, 9, 13), slots=40, status="close", assigned_staff_id=5),

    Trek(name="Sandakphu Trek", location="West Bengal", duration=7, price=14500, difficulty_level="Moderate", start_date=datetime(2026, 9, 18), end_date=datetime(2026, 9, 24), slots=25, status="Open", assigned_staff_id=6),

    Trek(name="Tarsar Marsar Trek", location="Jammu and Kashmir", duration=7, price=16500, difficulty_level="Difficult", start_date=datetime(2026, 10, 1), end_date=datetime(2026, 10, 7), slots=20, status="closed", assigned_staff_id=7),

    Trek(name="Kashmir Great Lakes Trek", location="Jammu and Kashmir", duration=8, price=18500, difficulty_level="Difficult", start_date=datetime(2026, 10, 10), end_date=datetime(2026, 10, 17), slots=20, status="Open", assigned_staff_id=8),

    Trek(name="Brahmatal Trek", location="Uttarakhand", duration=6, price=10500, difficulty_level="Moderate", start_date=datetime(2026, 11, 5), end_date=datetime(2026, 11, 10), slots=30, status="Open", assigned_staff_id=9),

    Trek(name="Kuari Pass Trek", location="Uttarakhand", duration=5, price=9800, difficulty_level="Moderate", start_date=datetime(2026, 11, 15), end_date=datetime(2026, 11, 19), slots=25, status="Open", assigned_staff_id=10),

    Trek(name="Nag Tibba Trek", location="Uttarakhand", duration=2, price=3000, difficulty_level="Easy", start_date=datetime(2026, 11, 28), end_date=datetime(2026, 11, 29), slots=35, status="Open", assigned_staff_id=11),

    Trek(name="Har Ki Dun Trek", location="Uttarakhand", duration=7, price=15500, difficulty_level="Moderate", start_date=datetime(2026, 12, 5), end_date=datetime(2026, 12, 11), slots=30, status="close", assigned_staff_id=2),

    Trek(name="Goechala Trek", location="Sikkim", duration=10, price=22000, difficulty_level="Difficult", start_date=datetime(2026, 12, 15), end_date=datetime(2026, 12, 24), slots=18, status="close", assigned_staff_id=3),

    Trek(name="Chadar Trek", location="Ladakh", duration=9, price=28000, difficulty_level="Difficult", start_date=datetime(2027, 1, 10), end_date=datetime(2027, 1, 18), slots=15, status="Open", assigned_staff_id=4),

    Trek(name="Beas Kund Trek", location="Himachal Pradesh", duration=3, price=6000, difficulty_level="Easy", start_date=datetime(2027, 2, 5), end_date=datetime(2027, 2, 7), slots=30, status="Open", assigned_staff_id=5),

    Trek(name="Rupin Pass Trek", location="Himachal Pradesh", duration=8, price=19500, difficulty_level="Difficult", start_date=datetime(2027, 3, 1), end_date=datetime(2027, 3, 8), slots=20, status="close", assigned_staff_id=6),
    ]
    db.session.add_all(treks)
    db.session.commit()

    bookings = [
    Booking(trek_id=1, user_id=12, date_of_booking=datetime(2026, 7, 25), status="Booked"),

    Booking(trek_id=2, user_id=13, date_of_booking=datetime(2026, 7, 26), status="Cancelled"),

    Booking(trek_id=3, user_id=14, date_of_booking=datetime(2026, 7, 27), status="Booked"),

    Booking(trek_id=4, user_id=15, date_of_booking=datetime(2026, 7, 28), status="Booked"),

    Booking(trek_id=5, user_id=12, date_of_booking=datetime(2026, 7, 29), status="Booked"),

    Booking(trek_id=6, user_id=13, date_of_booking=datetime(2026, 7, 30), status="Booked"),

    Booking(trek_id=7, user_id=14, date_of_booking=datetime(2026, 7, 31), status="Cancelled"),

    Booking(trek_id=8, user_id=15, date_of_booking=datetime(2026, 8, 1), status="Booked"),

    Booking(trek_id=9, user_id=12, date_of_booking=datetime(2026, 8, 2), status="Cancelled"),

    Booking(trek_id=10, user_id=13, date_of_booking=datetime(2026, 8, 3), status="Booked"),

    Booking(trek_id=11, user_id=14, date_of_booking=datetime(2026, 8, 4), status="Booked"),

    Booking(trek_id=12, user_id=15, date_of_booking=datetime(2026, 8, 5), status="Booked"),

    Booking(trek_id=13, user_id=12, date_of_booking=datetime(2026, 8, 6), status="Booked"),

    Booking(trek_id=14, user_id=13, date_of_booking=datetime(2026, 8, 7), status="Booked"),

    Booking(trek_id=15, user_id=14, date_of_booking=datetime(2026, 8, 8), status="Cancelled"),

    Booking(trek_id=1, user_id=15, date_of_booking=datetime(2026, 8, 9), status="Booked"),

    Booking(trek_id=2, user_id=12, date_of_booking=datetime(2026, 8, 10), status="Booked"),

    Booking(trek_id=3, user_id=13, date_of_booking=datetime(2026, 8, 11), status="Cancelled"),

    Booking(trek_id=4, user_id=14, date_of_booking=datetime(2026, 8, 12), status="Booked"),

    Booking(trek_id=5, user_id=15, date_of_booking=datetime(2026, 8, 13), status="Cancelled"),
    ]

    db.session.add_all(bookings)
    db.session.commit()