from datetime import datetime
from model import Booking, Staff, Trek, User, db

def seed_database():
    # 1. Admin
    if not User.query.filter_by(email="admin123@gmail.com").first():
        admin = User(
            email="admin123@gmail.com",
            name="Admin User",
            gender="Female",
            phone_number="9971220000",
            role="admin",
        )
        admin.password("admin123")
        db.session.add(admin)
        db.session.commit()

    if Staff.query.first():
        return

    # 2. Staff and Users
    users_data = [
        # Staff Users 
        User(name="Rahul Sharma", email="rahul@gmail.com", gender="M", phone_number="9000000001", role="staff", is_blacklist=False),
        User(name="Priya Singh", email="priya@gmail.com", gender="F", phone_number="9000000002", role="staff", is_blacklist=False),
        User(name="Amit Kumar", email="amit@gmail.com", gender="M", phone_number="9000000003", role="staff", is_blacklist=False),
        User(name="Sneha Patel", email="sneha@gmail.com", gender="F", phone_number="9000000004", role="staff", is_blacklist=False),
        
        # Regular Users
        User(name="Rohan Mehta", email="rohan@gmail.com", gender="M", phone_number="9000000005", role="user", is_blacklist=False),
        User(name="Anjali Verma", email="anjali@gmail.com", gender="F", phone_number="9000000006", role="user", is_blacklist=False),
        User(name="Karan Joshi", email="karan@gmail.com", gender="M", phone_number="9000000007", role="user", is_blacklist=False),
        User(name="Pooja Gupta", email="pooja@gmail.com", gender="F", phone_number="9000000008", role="user", is_blacklist=False),
        User(name="Harsh Patel", email="harsh@gmail.com", gender="M", phone_number="9000000009", role="user", is_blacklist=True), # Blacklisted
        User(name="Divya Kapoor", email="divya@gmail.com", gender="F", phone_number="9000000010", role="user", is_blacklist=False),
        # Generated Indian Users
        User(name="Kavya Iyer", email="kavya.iyer0@gmail.com", gender="M", phone_number="9000000000", role="user", is_blacklist=False),
        User(name="Riya Kulkarni", email="riya.kulkarni1@gmail.com", gender="M", phone_number="9000000001", role="user", is_blacklist=False),
        User(name="Aarav Reddy", email="aarav.reddy2@gmail.com", gender="F", phone_number="9000000002", role="user", is_blacklist=False),
        User(name="Priya Kumar", email="priya.kumar3@gmail.com", gender="F", phone_number="9000000003", role="user", is_blacklist=False),
        User(name="Rishi Sharma", email="rishi.sharma4@gmail.com", gender="F", phone_number="9000000004", role="user", is_blacklist=False),
        User(name="Vihaan Sharma", email="vihaan.sharma5@gmail.com", gender="M", phone_number="9000000005", role="user", is_blacklist=False),
        User(name="Priya Bose", email="priya.bose6@gmail.com", gender="F", phone_number="9000000006", role="user", is_blacklist=False),
        User(name="Priya Chatterjee", email="priya.chatterjee7@gmail.com", gender="M", phone_number="9000000007", role="user", is_blacklist=False),
        User(name="Anjali Reddy", email="anjali.reddy8@gmail.com", gender="M", phone_number="9000000008", role="user", is_blacklist=False),
        User(name="Rudra Das", email="rudra.das9@gmail.com", gender="M", phone_number="9000000009", role="user", is_blacklist=False),
        User(name="Rishi Joshi", email="rishi.joshi10@gmail.com", gender="F", phone_number="9000000010", role="user", is_blacklist=False),
        User(name="Aditya Nair", email="aditya.nair11@gmail.com", gender="F", phone_number="9000000011", role="user", is_blacklist=False),
        User(name="Sai Kumar", email="sai.kumar12@gmail.com", gender="F", phone_number="9000000012", role="user", is_blacklist=False),
        User(name="Amit Kulkarni", email="amit.kulkarni13@gmail.com", gender="F", phone_number="9000000013", role="user", is_blacklist=False),
        User(name="Krish Mehta", email="krish.mehta14@gmail.com", gender="F", phone_number="9000000014", role="user", is_blacklist=False),
        User(name="Diya Verma", email="diya.verma15@gmail.com", gender="M", phone_number="9000000015", role="user", is_blacklist=False),
        User(name="Sneha Kapoor", email="sneha.kapoor16@gmail.com", gender="F", phone_number="9000000016", role="user", is_blacklist=False),
        User(name="Rajesh Nair", email="rajesh.nair17@gmail.com", gender="F", phone_number="9000000017", role="user", is_blacklist=False),
        User(name="Advait Rao", email="advait.rao18@gmail.com", gender="M", phone_number="9000000018", role="user", is_blacklist=False),
        User(name="Sanjay Rao", email="sanjay.rao19@gmail.com", gender="F", phone_number="9000000019", role="user", is_blacklist=False),
        User(name="Ishaan Gupta", email="ishaan.gupta20@gmail.com", gender="F", phone_number="9000000020", role="user", is_blacklist=False),
        User(name="Krish Singh", email="krish.singh21@gmail.com", gender="M", phone_number="9000000021", role="user", is_blacklist=False),
        User(name="Ojas Rao", email="ojas.rao22@gmail.com", gender="M", phone_number="9000000022", role="user", is_blacklist=False),
        User(name="Advait Bose", email="advait.bose23@gmail.com", gender="F", phone_number="9000000023", role="user", is_blacklist=False),
        User(name="Aaradhya Das", email="aaradhya.das24@gmail.com", gender="M", phone_number="9000000024", role="user", is_blacklist=False),
        User(name="Ishaan Joshi", email="ishaan.joshi25@gmail.com", gender="F", phone_number="9000000025", role="user", is_blacklist=False),
        User(name="Pranav Kulkarni", email="pranav.kulkarni26@gmail.com", gender="F", phone_number="9000000026", role="user", is_blacklist=False),
        User(name="Anjali Bose", email="anjali.bose27@gmail.com", gender="F", phone_number="9000000027", role="user", is_blacklist=False),
        User(name="Neha Menon", email="neha.menon28@gmail.com", gender="F", phone_number="9000000028", role="user", is_blacklist=False),
        User(name="Rahul Singh", email="rahul.singh29@gmail.com", gender="M", phone_number="9000000029", role="user", is_blacklist=False),
        User(name="Krish Nair", email="krish.nair30@gmail.com", gender="M", phone_number="9000000030", role="user", is_blacklist=False),
        User(name="Kabir Rao", email="kabir.rao31@gmail.com", gender="M", phone_number="9000000031", role="user", is_blacklist=False),
        User(name="Nisha Rao", email="nisha.rao32@gmail.com", gender="F", phone_number="9000000032", role="user", is_blacklist=False),
        User(name="Rahul Singh", email="rahul.singh33@gmail.com", gender="M", phone_number="9000000033", role="user", is_blacklist=False),
        User(name="Aarav Verma", email="aarav.verma34@gmail.com", gender="F", phone_number="9000000034", role="user", is_blacklist=False),
        User(name="Rohan Menon", email="rohan.menon35@gmail.com", gender="F", phone_number="9000000035", role="user", is_blacklist=False),
        User(name="Pranav Iyer", email="pranav.iyer36@gmail.com", gender="M", phone_number="9000000036", role="user", is_blacklist=False),
        User(name="Amit Menon", email="amit.menon37@gmail.com", gender="F", phone_number="9000000037", role="user", is_blacklist=False),
        User(name="Divya Chatterjee", email="divya.chatterjee38@gmail.com", gender="F", phone_number="9000000038", role="user", is_blacklist=False),
        User(name="Gaurav Menon", email="gaurav.menon39@gmail.com", gender="F", phone_number="9000000039", role="user", is_blacklist=False),
    ]

    for user in users_data:
        if not User.query.filter_by(email=user.email).first():
            user.password("123456")
            db.session.add(user)
    db.session.commit()

    # Assign staff profiles
    staff_users = User.query.filter_by(role='staff').all()
    if len(staff_users) >= 4:
        staff_members = [
            Staff(user_id=staff_users[0].id, year_of_experience="5", approval_status="Approved"),
            Staff(user_id=staff_users[1].id, year_of_experience="4", approval_status="Rejected"),
            Staff(user_id=staff_users[2].id, year_of_experience="7", approval_status="Approved"),
            Staff(user_id=staff_users[3].id, year_of_experience="3", approval_status="Pending"),
        ]
        db.session.add_all(staff_members)
        db.session.commit()

    # 3. Treks (incorporating all statuses: Pending, Approved, Open, Closed, Completed)
    staff_id_1 = staff_users[0].id
    staff_id_2 = staff_users[2].id

    treks = [
        # Open Treks
        Trek(name="Kedarnath Trek", location="Uttarakhand", duration=6, price=12000, difficulty_level="Moderate", start_date=datetime(2026, 8, 10), end_date=datetime(2026, 8, 15), slots=30, status="Open", assigned_staff_id=staff_id_1),
        Trek(name="Hampta Pass Trek", location="Himachal Pradesh", duration=5, price=9500, difficulty_level="Easy", start_date=datetime(2026, 8, 20), end_date=datetime(2026, 8, 24), slots=25, status="Open", assigned_staff_id=staff_id_2),
        
        # Pending Trek
        Trek(name="Sandakphu Trek", location="West Bengal", duration=7, price=14500, difficulty_level="Moderate", start_date=datetime(2027, 9, 18), end_date=datetime(2027, 9, 24), slots=25, status="Pending", assigned_staff_id=staff_id_1),
        
        # Approved Trek
        Trek(name="Triund Trek", location="Himachal Pradesh", duration=2, price=3500, difficulty_level="Easy", start_date=datetime(2027, 9, 12), end_date=datetime(2027, 9, 13), slots=40, status="Approved", assigned_staff_id=staff_id_2),

        # Closed Trek
        Trek(name="Goechala Trek", location="Sikkim", duration=10, price=22000, difficulty_level="Difficult", start_date=datetime(2026, 12, 15), end_date=datetime(2026, 12, 24), slots=18, status="Closed", assigned_staff_id=staff_id_1),

        # Completed Trek
        Trek(name="Valley of Flowers Trek", location="Uttarakhand", duration=4, price=8500, difficulty_level="Easy", start_date=datetime(2025, 9, 2), end_date=datetime(2025, 9, 5), slots=20, status="Completed", assigned_staff_id=staff_id_2),
        # Generated Indian Treks
        Trek(name="Roopkund Trek", location="Uttarakhand", duration=9, price=21000, difficulty_level="Moderate", start_date=datetime(2026, 7, 1), end_date=datetime(2026, 7, 10), slots=31, status="Approved", assigned_staff_id=staff_id_1),
        Trek(name="Chadar Trek", location="Ladakh", duration=12, price=4600, difficulty_level="Easy", start_date=datetime(2027, 2, 22), end_date=datetime(2027, 3, 6), slots=19, status="Approved", assigned_staff_id=staff_id_2),
        Trek(name="Kashmir Great Lakes", location="Jammu & Kashmir", duration=5, price=11700, difficulty_level="Easy", start_date=datetime(2026, 10, 26), end_date=datetime(2026, 10, 31), slots=22, status="Closed", assigned_staff_id=staff_id_1),
        Trek(name="Bhrigu Lake", location="Himachal Pradesh", duration=5, price=5800, difficulty_level="Moderate", start_date=datetime(2027, 1, 30), end_date=datetime(2027, 2, 4), slots=35, status="Pending", assigned_staff_id=staff_id_2),
        Trek(name="Kheerganga", location="Himachal Pradesh", duration=4, price=21200, difficulty_level="Difficult", start_date=datetime(2027, 2, 23), end_date=datetime(2027, 2, 27), slots=45, status="Completed", assigned_staff_id=staff_id_1),
        Trek(name="Stok Kangri", location="Ladakh", duration=2, price=19500, difficulty_level="Easy", start_date=datetime(2027, 4, 22), end_date=datetime(2027, 4, 24), slots=31, status="Pending", assigned_staff_id=staff_id_2),
        Trek(name="Markha Valley", location="Ladakh", duration=7, price=19700, difficulty_level="Difficult", start_date=datetime(2026, 12, 2), end_date=datetime(2026, 12, 9), slots=35, status="Completed", assigned_staff_id=staff_id_1),
        Trek(name="Goechala", location="Sikkim", duration=11, price=23100, difficulty_level="Moderate", start_date=datetime(2026, 9, 4), end_date=datetime(2026, 9, 15), slots=29, status="Approved", assigned_staff_id=staff_id_2),
        Trek(name="Tarsar Marsar", location="Jammu & Kashmir", duration=4, price=11300, difficulty_level="Moderate", start_date=datetime(2026, 7, 8), end_date=datetime(2026, 7, 12), slots=17, status="Open", assigned_staff_id=staff_id_1),
        Trek(name="Brahmatal", location="Uttarakhand", duration=11, price=24600, difficulty_level="Difficult", start_date=datetime(2026, 6, 22), end_date=datetime(2026, 7, 3), slots=23, status="Pending", assigned_staff_id=staff_id_2),
        Trek(name="Har Ki Dun", location="Uttarakhand", duration=2, price=4100, difficulty_level="Moderate", start_date=datetime(2026, 11, 17), end_date=datetime(2026, 11, 19), slots=50, status="Completed", assigned_staff_id=staff_id_1),
        Trek(name="Kuari Pass", location="Uttarakhand", duration=11, price=18800, difficulty_level="Difficult", start_date=datetime(2026, 10, 3), end_date=datetime(2026, 10, 14), slots=48, status="Pending", assigned_staff_id=staff_id_2),
        Trek(name="Pangarchulla Peak", location="Uttarakhand", duration=12, price=24200, difficulty_level="Moderate", start_date=datetime(2026, 11, 8), end_date=datetime(2026, 11, 20), slots=25, status="Completed", assigned_staff_id=staff_id_1),
        Trek(name="Annapurna Base Camp", location="Nepal/India Border", duration=12, price=23400, difficulty_level="Moderate", start_date=datetime(2027, 3, 23), end_date=datetime(2027, 4, 4), slots=21, status="Closed", assigned_staff_id=staff_id_2),
        Trek(name="Chandrashila", location="Uttarakhand", duration=11, price=10000, difficulty_level="Easy", start_date=datetime(2026, 9, 18), end_date=datetime(2026, 9, 29), slots=33, status="Pending", assigned_staff_id=staff_id_1),
        Trek(name="Dayara Bugyal", location="Uttarakhand", duration=2, price=23300, difficulty_level="Difficult", start_date=datetime(2026, 10, 6), end_date=datetime(2026, 10, 8), slots=40, status="Open", assigned_staff_id=staff_id_2),
        Trek(name="Deoria Tal", location="Uttarakhand", duration=2, price=21600, difficulty_level="Difficult", start_date=datetime(2026, 6, 16), end_date=datetime(2026, 6, 18), slots=43, status="Closed", assigned_staff_id=staff_id_1),
        Trek(name="Dodital", location="Uttarakhand", duration=3, price=8500, difficulty_level="Easy", start_date=datetime(2026, 8, 18), end_date=datetime(2026, 8, 21), slots=44, status="Approved", assigned_staff_id=staff_id_2),
        Trek(name="Kedarkantha", location="Uttarakhand", duration=4, price=10700, difficulty_level="Easy", start_date=datetime(2027, 5, 24), end_date=datetime(2027, 5, 28), slots=17, status="Open", assigned_staff_id=staff_id_1),
        Trek(name="Rupin Pass", location="Himachal Pradesh", duration=5, price=13700, difficulty_level="Easy", start_date=datetime(2027, 4, 23), end_date=datetime(2027, 4, 28), slots=30, status="Pending", assigned_staff_id=staff_id_2),
        Trek(name="Buran Ghati", location="Himachal Pradesh", duration=10, price=8300, difficulty_level="Easy", start_date=datetime(2026, 12, 8), end_date=datetime(2026, 12, 18), slots=28, status="Completed", assigned_staff_id=staff_id_1),
        Trek(name="Pin Parvati Pass", location="Himachal Pradesh", duration=10, price=21500, difficulty_level="Easy", start_date=datetime(2026, 6, 24), end_date=datetime(2026, 7, 4), slots=40, status="Approved", assigned_staff_id=staff_id_2),
        Trek(name="Hampta Pass", location="Himachal Pradesh", duration=6, price=7600, difficulty_level="Moderate", start_date=datetime(2026, 12, 28), end_date=datetime(2027, 1, 3), slots=21, status="Pending", assigned_staff_id=staff_id_1),
        Trek(name="Beas Kund", location="Himachal Pradesh", duration=5, price=3400, difficulty_level="Easy", start_date=datetime(2026, 5, 14), end_date=datetime(2026, 5, 19), slots=17, status="Pending", assigned_staff_id=staff_id_2),
        Trek(name="Prashar Lake", location="Himachal Pradesh", duration=4, price=3200, difficulty_level="Difficult", start_date=datetime(2027, 1, 8), end_date=datetime(2027, 1, 12), slots=46, status="Closed", assigned_staff_id=staff_id_1),
        Trek(name="Trikund", location="Himachal Pradesh", duration=2, price=19400, difficulty_level="Moderate", start_date=datetime(2026, 7, 31), end_date=datetime(2026, 8, 2), slots=21, status="Closed", assigned_staff_id=staff_id_2),
        Trek(name="Rajmachi", location="Maharashtra", duration=3, price=6700, difficulty_level="Easy", start_date=datetime(2026, 8, 17), end_date=datetime(2026, 8, 20), slots=24, status="Open", assigned_staff_id=staff_id_1),
        Trek(name="Harishchandragad", location="Maharashtra", duration=5, price=11500, difficulty_level="Difficult", start_date=datetime(2026, 12, 2), end_date=datetime(2026, 12, 7), slots=15, status="Open", assigned_staff_id=staff_id_2),
        Trek(name="Kalsubai", location="Maharashtra", duration=10, price=13300, difficulty_level="Easy", start_date=datetime(2027, 2, 23), end_date=datetime(2027, 3, 5), slots=22, status="Approved", assigned_staff_id=staff_id_1),
        Trek(name="Torna Fort", location="Maharashtra", duration=10, price=7100, difficulty_level="Difficult", start_date=datetime(2027, 3, 14), end_date=datetime(2027, 3, 24), slots=34, status="Open", assigned_staff_id=staff_id_2),
        Trek(name="Lohagad", location="Maharashtra", duration=11, price=15200, difficulty_level="Difficult", start_date=datetime(2026, 8, 5), end_date=datetime(2026, 8, 16), slots=43, status="Pending", assigned_staff_id=staff_id_1),
        Trek(name="Visapur", location="Maharashtra", duration=2, price=11100, difficulty_level="Moderate", start_date=datetime(2026, 11, 5), end_date=datetime(2026, 11, 7), slots=41, status="Pending", assigned_staff_id=staff_id_2),
        Trek(name="Devkund Waterfall", location="Maharashtra", duration=7, price=25000, difficulty_level="Easy", start_date=datetime(2026, 12, 8), end_date=datetime(2026, 12, 15), slots=26, status="Completed", assigned_staff_id=staff_id_1),
        Trek(name="Sinhagad", location="Maharashtra", duration=9, price=16500, difficulty_level="Difficult", start_date=datetime(2026, 5, 31), end_date=datetime(2026, 6, 9), slots=40, status="Completed", assigned_staff_id=staff_id_2),
        Trek(name="Dudhsagar", location="Goa/Karnataka", duration=5, price=7800, difficulty_level="Moderate", start_date=datetime(2026, 10, 10), end_date=datetime(2026, 10, 15), slots=50, status="Approved", assigned_staff_id=staff_id_1),
        Trek(name="Chembra Peak", location="Kerala", duration=8, price=25000, difficulty_level="Moderate", start_date=datetime(2026, 8, 14), end_date=datetime(2026, 8, 22), slots=26, status="Approved", assigned_staff_id=staff_id_2),
        Trek(name="Munnar", location="Kerala", duration=2, price=20200, difficulty_level="Easy", start_date=datetime(2026, 7, 2), end_date=datetime(2026, 7, 4), slots=44, status="Pending", assigned_staff_id=staff_id_1),
        Trek(name="Agasthyakoodam", location="Kerala", duration=12, price=18300, difficulty_level="Difficult", start_date=datetime(2026, 4, 26), end_date=datetime(2026, 5, 8), slots=18, status="Open", assigned_staff_id=staff_id_2),
        Trek(name="Kudremukh", location="Karnataka", duration=11, price=10200, difficulty_level="Moderate", start_date=datetime(2026, 11, 8), end_date=datetime(2026, 11, 19), slots=38, status="Approved", assigned_staff_id=staff_id_1),
        Trek(name="Kumara Parvatha", location="Karnataka", duration=4, price=5900, difficulty_level="Moderate", start_date=datetime(2026, 5, 24), end_date=datetime(2026, 5, 28), slots=33, status="Closed", assigned_staff_id=staff_id_2),
        Trek(name="Tadiandamol", location="Karnataka", duration=12, price=11100, difficulty_level="Moderate", start_date=datetime(2026, 7, 31), end_date=datetime(2026, 8, 12), slots=43, status="Closed", assigned_staff_id=staff_id_1),
        Trek(name="Mullayanagiri", location="Karnataka", duration=10, price=10800, difficulty_level="Difficult", start_date=datetime(2027, 1, 27), end_date=datetime(2027, 2, 6), slots=35, status="Closed", assigned_staff_id=staff_id_2),
        Trek(name="Kopatty", location="Karnataka", duration=12, price=11900, difficulty_level="Easy", start_date=datetime(2026, 10, 21), end_date=datetime(2026, 11, 2), slots=23, status="Open", assigned_staff_id=staff_id_1),
        Trek(name="Nishani Motte", location="Karnataka", duration=9, price=18200, difficulty_level="Difficult", start_date=datetime(2026, 10, 19), end_date=datetime(2026, 10, 28), slots=44, status="Approved", assigned_staff_id=staff_id_2),
        Trek(name="Skandagiri", location="Karnataka", duration=8, price=20400, difficulty_level="Easy", start_date=datetime(2026, 10, 23), end_date=datetime(2026, 10, 31), slots=44, status="Closed", assigned_staff_id=staff_id_1),
        Trek(name="Anthargange", location="Karnataka", duration=11, price=6800, difficulty_level="Moderate", start_date=datetime(2027, 3, 14), end_date=datetime(2027, 3, 25), slots=22, status="Approved", assigned_staff_id=staff_id_2),
        Trek(name="Savandurga", location="Karnataka", duration=7, price=17300, difficulty_level="Difficult", start_date=datetime(2027, 2, 26), end_date=datetime(2027, 3, 5), slots=23, status="Pending", assigned_staff_id=staff_id_1),
        Trek(name="Dzukou Valley", location="Nagaland/Manipur", duration=6, price=17500, difficulty_level="Moderate", start_date=datetime(2027, 4, 9), end_date=datetime(2027, 4, 15), slots=41, status="Approved", assigned_staff_id=staff_id_2),
        Trek(name="Nongriat", location="Meghalaya", duration=3, price=15700, difficulty_level="Easy", start_date=datetime(2027, 4, 1), end_date=datetime(2027, 4, 4), slots=40, status="Open", assigned_staff_id=staff_id_1),
        Trek(name="David Scotts Trail", location="Meghalaya", duration=5, price=20600, difficulty_level="Easy", start_date=datetime(2026, 5, 4), end_date=datetime(2026, 5, 9), slots=15, status="Closed", assigned_staff_id=staff_id_2),
    ]
    db.session.add_all(treks)
    db.session.commit()

    # 4. Bookings (Booked, Cancelled, Completed)
    regular_users = User.query.filter_by(role='user').all()
    if len(regular_users) >= 4 and len(Trek.query.all()) >= 6:
        u1, u2, u3, u4 = regular_users[0].id, regular_users[1].id, regular_users[2].id, regular_users[3].id
        treks_db = Trek.query.all()
        t_open_1 = treks_db[0].trek_id
        t_open_2 = treks_db[1].trek_id
        t_closed = treks_db[4].trek_id
        t_completed = treks_db[5].trek_id

        bookings = [
            # Booked
            Booking(trek_id=t_open_1, user_id=u1, date_of_booking=datetime(2026, 7, 25), status="Booked"),
            Booking(trek_id=t_open_1, user_id=u2, date_of_booking=datetime(2026, 7, 26), status="Booked"),
            Booking(trek_id=t_open_2, user_id=u3, date_of_booking=datetime(2026, 7, 27), status="Booked"),
            
            # Cancelled
            Booking(trek_id=t_open_2, user_id=u4, date_of_booking=datetime(2026, 7, 28), status="Cancelled"),
            Booking(trek_id=t_closed, user_id=u1, date_of_booking=datetime(2026, 7, 29), status="Cancelled"),

            # Completed
            Booking(trek_id=t_completed, user_id=u2, date_of_booking=datetime(2025, 8, 1), status="Completed", completion_details="Successfully completed. Great stamina shown."),
            Booking(trek_id=t_completed, user_id=u3, date_of_booking=datetime(2025, 8, 2), status="Completed", completion_details="Completed with minor altitude sickness but recovered well."),
            # Generated Bookings
            Booking(trek_id=treks_db[12].trek_id, user_id=regular_users[9].id, date_of_booking=datetime(2026, 3, 6), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[47].trek_id, user_id=regular_users[10].id, date_of_booking=datetime(2025, 8, 28), status="Cancelled"),
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[13].id, date_of_booking=datetime(2025, 12, 8), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[17].id, date_of_booking=datetime(2025, 10, 4), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[40].trek_id, user_id=regular_users[38].id, date_of_booking=datetime(2025, 7, 10), status="Booked"),
            Booking(trek_id=treks_db[37].trek_id, user_id=regular_users[8].id, date_of_booking=datetime(2025, 5, 31), status="Booked"),
            Booking(trek_id=treks_db[35].trek_id, user_id=regular_users[33].id, date_of_booking=datetime(2025, 8, 18), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[37].trek_id, user_id=regular_users[43].id, date_of_booking=datetime(2026, 3, 3), status="Cancelled"),
            Booking(trek_id=treks_db[19].trek_id, user_id=regular_users[17].id, date_of_booking=datetime(2026, 4, 15), status="Cancelled"),
            Booking(trek_id=treks_db[44].trek_id, user_id=regular_users[28].id, date_of_booking=datetime(2025, 12, 21), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[37].trek_id, user_id=regular_users[5].id, date_of_booking=datetime(2025, 10, 30), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[25].trek_id, user_id=regular_users[24].id, date_of_booking=datetime(2025, 12, 12), status="Booked"),
            Booking(trek_id=treks_db[49].trek_id, user_id=regular_users[30].id, date_of_booking=datetime(2026, 1, 23), status="Cancelled"),
            Booking(trek_id=treks_db[54].trek_id, user_id=regular_users[39].id, date_of_booking=datetime(2025, 6, 9), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[36].trek_id, user_id=regular_users[24].id, date_of_booking=datetime(2025, 5, 6), status="Cancelled"),
            Booking(trek_id=treks_db[55].trek_id, user_id=regular_users[9].id, date_of_booking=datetime(2025, 2, 8), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[31].trek_id, user_id=regular_users[23].id, date_of_booking=datetime(2025, 11, 28), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[52].trek_id, user_id=regular_users[38].id, date_of_booking=datetime(2025, 8, 24), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[22].trek_id, user_id=regular_users[27].id, date_of_booking=datetime(2025, 3, 24), status="Booked"),
            Booking(trek_id=treks_db[20].trek_id, user_id=regular_users[5].id, date_of_booking=datetime(2026, 5, 4), status="Booked"),
            Booking(trek_id=treks_db[53].trek_id, user_id=regular_users[30].id, date_of_booking=datetime(2025, 6, 26), status="Cancelled"),
            Booking(trek_id=treks_db[52].trek_id, user_id=regular_users[5].id, date_of_booking=datetime(2026, 4, 17), status="Booked"),
            Booking(trek_id=treks_db[43].trek_id, user_id=regular_users[8].id, date_of_booking=datetime(2025, 7, 1), status="Cancelled"),
            Booking(trek_id=treks_db[42].trek_id, user_id=regular_users[20].id, date_of_booking=datetime(2025, 3, 28), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[29].trek_id, user_id=regular_users[20].id, date_of_booking=datetime(2025, 11, 10), status="Cancelled"),
            Booking(trek_id=treks_db[46].trek_id, user_id=regular_users[7].id, date_of_booking=datetime(2025, 7, 29), status="Cancelled"),
            Booking(trek_id=treks_db[45].trek_id, user_id=regular_users[28].id, date_of_booking=datetime(2026, 3, 1), status="Booked"),
            Booking(trek_id=treks_db[48].trek_id, user_id=regular_users[33].id, date_of_booking=datetime(2025, 10, 14), status="Cancelled"),
            Booking(trek_id=treks_db[48].trek_id, user_id=regular_users[13].id, date_of_booking=datetime(2026, 1, 17), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[13].trek_id, user_id=regular_users[15].id, date_of_booking=datetime(2026, 2, 5), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[14].trek_id, user_id=regular_users[26].id, date_of_booking=datetime(2025, 12, 21), status="Cancelled"),
            Booking(trek_id=treks_db[8].trek_id, user_id=regular_users[30].id, date_of_booking=datetime(2026, 5, 7), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[10].trek_id, user_id=regular_users[41].id, date_of_booking=datetime(2025, 8, 31), status="Booked"),
            Booking(trek_id=treks_db[10].trek_id, user_id=regular_users[18].id, date_of_booking=datetime(2025, 7, 25), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[12].trek_id, user_id=regular_users[40].id, date_of_booking=datetime(2025, 7, 2), status="Booked"),
            Booking(trek_id=treks_db[34].trek_id, user_id=regular_users[31].id, date_of_booking=datetime(2025, 7, 6), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[21].trek_id, user_id=regular_users[28].id, date_of_booking=datetime(2026, 1, 30), status="Cancelled"),
            Booking(trek_id=treks_db[54].trek_id, user_id=regular_users[42].id, date_of_booking=datetime(2026, 5, 8), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[6].id, date_of_booking=datetime(2025, 1, 2), status="Cancelled"),
            Booking(trek_id=treks_db[49].trek_id, user_id=regular_users[24].id, date_of_booking=datetime(2025, 9, 2), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[38].trek_id, user_id=regular_users[18].id, date_of_booking=datetime(2025, 12, 30), status="Booked"),
            Booking(trek_id=treks_db[43].trek_id, user_id=regular_users[6].id, date_of_booking=datetime(2025, 7, 7), status="Cancelled"),
            Booking(trek_id=treks_db[43].trek_id, user_id=regular_users[34].id, date_of_booking=datetime(2025, 6, 14), status="Booked"),
            Booking(trek_id=treks_db[10].trek_id, user_id=regular_users[38].id, date_of_booking=datetime(2025, 6, 3), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[18].trek_id, user_id=regular_users[32].id, date_of_booking=datetime(2025, 9, 21), status="Cancelled"),
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[29].id, date_of_booking=datetime(2025, 10, 4), status="Booked"),
            Booking(trek_id=treks_db[16].trek_id, user_id=regular_users[36].id, date_of_booking=datetime(2026, 3, 4), status="Booked"),
            Booking(trek_id=treks_db[14].trek_id, user_id=regular_users[18].id, date_of_booking=datetime(2025, 3, 18), status="Cancelled"),
            Booking(trek_id=treks_db[26].trek_id, user_id=regular_users[21].id, date_of_booking=datetime(2026, 4, 9), status="Booked"),
            Booking(trek_id=treks_db[55].trek_id, user_id=regular_users[43].id, date_of_booking=datetime(2025, 3, 12), status="Cancelled"),
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[7].id, date_of_booking=datetime(2025, 12, 16), status="Cancelled"),
            Booking(trek_id=treks_db[26].trek_id, user_id=regular_users[7].id, date_of_booking=datetime(2026, 4, 28), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[40].trek_id, user_id=regular_users[26].id, date_of_booking=datetime(2026, 5, 12), status="Booked"),
            Booking(trek_id=treks_db[34].trek_id, user_id=regular_users[4].id, date_of_booking=datetime(2025, 12, 8), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[9].trek_id, user_id=regular_users[12].id, date_of_booking=datetime(2025, 5, 20), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[18].trek_id, user_id=regular_users[8].id, date_of_booking=datetime(2026, 2, 12), status="Booked"),
            Booking(trek_id=treks_db[47].trek_id, user_id=regular_users[20].id, date_of_booking=datetime(2025, 10, 24), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[49].trek_id, user_id=regular_users[18].id, date_of_booking=datetime(2026, 4, 23), status="Cancelled"),
            Booking(trek_id=treks_db[24].trek_id, user_id=regular_users[18].id, date_of_booking=datetime(2026, 3, 9), status="Cancelled"),
            Booking(trek_id=treks_db[28].trek_id, user_id=regular_users[10].id, date_of_booking=datetime(2025, 10, 23), status="Booked"),
            Booking(trek_id=treks_db[41].trek_id, user_id=regular_users[7].id, date_of_booking=datetime(2025, 3, 14), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[22].trek_id, user_id=regular_users[12].id, date_of_booking=datetime(2025, 6, 25), status="Cancelled"),
            Booking(trek_id=treks_db[44].trek_id, user_id=regular_users[34].id, date_of_booking=datetime(2025, 10, 3), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[30].trek_id, user_id=regular_users[38].id, date_of_booking=datetime(2026, 2, 10), status="Booked"),
            Booking(trek_id=treks_db[33].trek_id, user_id=regular_users[4].id, date_of_booking=datetime(2025, 7, 4), status="Cancelled"),
            Booking(trek_id=treks_db[11].trek_id, user_id=regular_users[23].id, date_of_booking=datetime(2025, 3, 29), status="Cancelled"),
            Booking(trek_id=treks_db[27].trek_id, user_id=regular_users[19].id, date_of_booking=datetime(2025, 8, 5), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[34].trek_id, user_id=regular_users[21].id, date_of_booking=datetime(2025, 5, 4), status="Booked"),
            Booking(trek_id=treks_db[38].trek_id, user_id=regular_users[6].id, date_of_booking=datetime(2025, 2, 6), status="Booked"),
            Booking(trek_id=treks_db[48].trek_id, user_id=regular_users[34].id, date_of_booking=datetime(2025, 11, 3), status="Booked"),
            Booking(trek_id=treks_db[30].trek_id, user_id=regular_users[6].id, date_of_booking=datetime(2025, 10, 17), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[18].trek_id, user_id=regular_users[6].id, date_of_booking=datetime(2025, 3, 19), status="Cancelled"),
            Booking(trek_id=treks_db[9].trek_id, user_id=regular_users[27].id, date_of_booking=datetime(2025, 4, 15), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[37].trek_id, user_id=regular_users[8].id, date_of_booking=datetime(2026, 3, 18), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[17].trek_id, user_id=regular_users[43].id, date_of_booking=datetime(2025, 2, 22), status="Cancelled"),
            Booking(trek_id=treks_db[36].trek_id, user_id=regular_users[11].id, date_of_booking=datetime(2025, 10, 14), status="Booked"),
            Booking(trek_id=treks_db[49].trek_id, user_id=regular_users[36].id, date_of_booking=datetime(2025, 8, 10), status="Cancelled"),
            Booking(trek_id=treks_db[22].trek_id, user_id=regular_users[28].id, date_of_booking=datetime(2025, 5, 10), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[6].trek_id, user_id=regular_users[23].id, date_of_booking=datetime(2025, 6, 23), status="Booked"),
            Booking(trek_id=treks_db[54].trek_id, user_id=regular_users[29].id, date_of_booking=datetime(2025, 7, 10), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[53].trek_id, user_id=regular_users[29].id, date_of_booking=datetime(2025, 11, 5), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[11].trek_id, user_id=regular_users[28].id, date_of_booking=datetime(2025, 6, 17), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[45].trek_id, user_id=regular_users[11].id, date_of_booking=datetime(2025, 9, 3), status="Cancelled"),
            Booking(trek_id=treks_db[8].trek_id, user_id=regular_users[11].id, date_of_booking=datetime(2025, 7, 23), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[47].trek_id, user_id=regular_users[13].id, date_of_booking=datetime(2025, 3, 9), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[38].trek_id, user_id=regular_users[15].id, date_of_booking=datetime(2025, 4, 3), status="Booked"),
            Booking(trek_id=treks_db[17].trek_id, user_id=regular_users[8].id, date_of_booking=datetime(2025, 6, 10), status="Cancelled"),
            Booking(trek_id=treks_db[14].trek_id, user_id=regular_users[19].id, date_of_booking=datetime(2025, 10, 20), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[24].id, date_of_booking=datetime(2025, 3, 24), status="Cancelled"),
            Booking(trek_id=treks_db[13].trek_id, user_id=regular_users[29].id, date_of_booking=datetime(2025, 12, 4), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[10].trek_id, user_id=regular_users[21].id, date_of_booking=datetime(2025, 4, 10), status="Cancelled"),
            Booking(trek_id=treks_db[42].trek_id, user_id=regular_users[35].id, date_of_booking=datetime(2026, 1, 18), status="Booked"),
            Booking(trek_id=treks_db[10].trek_id, user_id=regular_users[19].id, date_of_booking=datetime(2025, 1, 29), status="Cancelled"),
            Booking(trek_id=treks_db[34].trek_id, user_id=regular_users[11].id, date_of_booking=datetime(2025, 9, 17), status="Cancelled"),
            Booking(trek_id=treks_db[50].trek_id, user_id=regular_users[30].id, date_of_booking=datetime(2026, 4, 24), status="Booked"),
            Booking(trek_id=treks_db[33].trek_id, user_id=regular_users[39].id, date_of_booking=datetime(2025, 12, 15), status="Booked"),
            Booking(trek_id=treks_db[13].trek_id, user_id=regular_users[5].id, date_of_booking=datetime(2026, 1, 18), status="Booked"),
            Booking(trek_id=treks_db[35].trek_id, user_id=regular_users[33].id, date_of_booking=datetime(2025, 9, 24), status="Booked"),
            Booking(trek_id=treks_db[8].trek_id, user_id=regular_users[20].id, date_of_booking=datetime(2026, 3, 18), status="Booked"),
            Booking(trek_id=treks_db[42].trek_id, user_id=regular_users[27].id, date_of_booking=datetime(2026, 3, 1), status="Booked"),
            Booking(trek_id=treks_db[46].trek_id, user_id=regular_users[21].id, date_of_booking=datetime(2025, 3, 10), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[8].trek_id, user_id=regular_users[37].id, date_of_booking=datetime(2025, 2, 1), status="Cancelled"),
            Booking(trek_id=treks_db[20].trek_id, user_id=regular_users[19].id, date_of_booking=datetime(2025, 2, 1), status="Booked"),
            Booking(trek_id=treks_db[38].trek_id, user_id=regular_users[22].id, date_of_booking=datetime(2025, 7, 3), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[28].trek_id, user_id=regular_users[41].id, date_of_booking=datetime(2026, 5, 3), status="Booked"),
            Booking(trek_id=treks_db[41].trek_id, user_id=regular_users[40].id, date_of_booking=datetime(2026, 2, 26), status="Cancelled"),
            Booking(trek_id=treks_db[44].trek_id, user_id=regular_users[35].id, date_of_booking=datetime(2025, 7, 22), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[47].trek_id, user_id=regular_users[8].id, date_of_booking=datetime(2025, 8, 18), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[19].trek_id, user_id=regular_users[42].id, date_of_booking=datetime(2025, 8, 13), status="Booked"),
            Booking(trek_id=treks_db[20].trek_id, user_id=regular_users[18].id, date_of_booking=datetime(2025, 7, 23), status="Booked"),
            Booking(trek_id=treks_db[25].trek_id, user_id=regular_users[7].id, date_of_booking=datetime(2026, 2, 9), status="Booked"),
            Booking(trek_id=treks_db[38].trek_id, user_id=regular_users[27].id, date_of_booking=datetime(2025, 3, 12), status="Cancelled"),
            Booking(trek_id=treks_db[8].trek_id, user_id=regular_users[9].id, date_of_booking=datetime(2025, 11, 14), status="Completed", completion_details="Excellent performance"),
            Booking(trek_id=treks_db[33].trek_id, user_id=regular_users[39].id, date_of_booking=datetime(2025, 2, 5), status="Cancelled"),
            Booking(trek_id=treks_db[8].trek_id, user_id=regular_users[31].id, date_of_booking=datetime(2025, 1, 5), status="Cancelled"),
            Booking(trek_id=treks_db[36].trek_id, user_id=regular_users[30].id, date_of_booking=datetime(2026, 4, 24), status="Cancelled"),
            Booking(trek_id=treks_db[46].trek_id, user_id=regular_users[29].id, date_of_booking=datetime(2026, 4, 9), status="Cancelled"),
            Booking(trek_id=treks_db[20].trek_id, user_id=regular_users[25].id, date_of_booking=datetime(2025, 4, 5), status="Booked"),
            Booking(trek_id=treks_db[38].trek_id, user_id=regular_users[4].id, date_of_booking=datetime(2026, 1, 7), status="Cancelled"),
            Booking(trek_id=treks_db[28].trek_id, user_id=regular_users[16].id, date_of_booking=datetime(2025, 6, 24), status="Booked"),
            Booking(trek_id=treks_db[55].trek_id, user_id=regular_users[34].id, date_of_booking=datetime(2025, 1, 26), status="Booked"),
            Booking(trek_id=treks_db[16].trek_id, user_id=regular_users[4].id, date_of_booking=datetime(2026, 3, 28), status="Booked"),
            Booking(trek_id=treks_db[37].trek_id, user_id=regular_users[31].id, date_of_booking=datetime(2025, 8, 19), status="Booked"),
            Booking(trek_id=treks_db[30].trek_id, user_id=regular_users[30].id, date_of_booking=datetime(2026, 2, 28), status="Cancelled"),
            Booking(trek_id=treks_db[33].trek_id, user_id=regular_users[16].id, date_of_booking=datetime(2025, 7, 16), status="Booked"),
            Booking(trek_id=treks_db[46].trek_id, user_id=regular_users[31].id, date_of_booking=datetime(2025, 12, 25), status="Cancelled"),
            Booking(trek_id=treks_db[9].trek_id, user_id=regular_users[25].id, date_of_booking=datetime(2026, 2, 10), status="Booked"),
            Booking(trek_id=treks_db[27].trek_id, user_id=regular_users[13].id, date_of_booking=datetime(2025, 7, 30), status="Cancelled"),
            Booking(trek_id=treks_db[15].trek_id, user_id=regular_users[8].id, date_of_booking=datetime(2025, 5, 15), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[26].trek_id, user_id=regular_users[16].id, date_of_booking=datetime(2025, 6, 15), status="Booked"),
            Booking(trek_id=treks_db[12].trek_id, user_id=regular_users[17].id, date_of_booking=datetime(2025, 7, 7), status="Completed", completion_details="Needed some help but finished"),
            Booking(trek_id=treks_db[6].trek_id, user_id=regular_users[38].id, date_of_booking=datetime(2026, 2, 3), status="Cancelled"),
            Booking(trek_id=treks_db[6].trek_id, user_id=regular_users[4].id, date_of_booking=datetime(2026, 1, 26), status="Booked"),
            Booking(trek_id=treks_db[38].trek_id, user_id=regular_users[37].id, date_of_booking=datetime(2025, 1, 18), status="Booked"),
            Booking(trek_id=treks_db[11].trek_id, user_id=regular_users[8].id, date_of_booking=datetime(2025, 8, 4), status="Cancelled"),
            Booking(trek_id=treks_db[50].trek_id, user_id=regular_users[36].id, date_of_booking=datetime(2025, 8, 5), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[33].trek_id, user_id=regular_users[19].id, date_of_booking=datetime(2025, 12, 2), status="Cancelled"),
            Booking(trek_id=treks_db[43].trek_id, user_id=regular_users[40].id, date_of_booking=datetime(2025, 11, 18), status="Booked"),
            Booking(trek_id=treks_db[45].trek_id, user_id=regular_users[9].id, date_of_booking=datetime(2026, 4, 30), status="Completed", completion_details="Showed great stamina"),
            Booking(trek_id=treks_db[31].trek_id, user_id=regular_users[10].id, date_of_booking=datetime(2026, 3, 1), status="Cancelled"),
            Booking(trek_id=treks_db[10].trek_id, user_id=regular_users[19].id, date_of_booking=datetime(2025, 11, 3), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[36].trek_id, user_id=regular_users[43].id, date_of_booking=datetime(2025, 8, 6), status="Booked"),
            Booking(trek_id=treks_db[12].trek_id, user_id=regular_users[25].id, date_of_booking=datetime(2026, 2, 13), status="Booked"),
            Booking(trek_id=treks_db[21].trek_id, user_id=regular_users[25].id, date_of_booking=datetime(2025, 4, 27), status="Cancelled"),
            Booking(trek_id=treks_db[28].trek_id, user_id=regular_users[35].id, date_of_booking=datetime(2026, 2, 4), status="Completed", completion_details="Minor altitude sickness but completed"),
            Booking(trek_id=treks_db[48].trek_id, user_id=regular_users[17].id, date_of_booking=datetime(2025, 5, 21), status="Booked"),
            Booking(trek_id=treks_db[54].trek_id, user_id=regular_users[29].id, date_of_booking=datetime(2025, 4, 21), status="Cancelled"),
            Booking(trek_id=treks_db[41].trek_id, user_id=regular_users[43].id, date_of_booking=datetime(2025, 2, 5), status="Booked"),
            Booking(trek_id=treks_db[54].trek_id, user_id=regular_users[23].id, date_of_booking=datetime(2025, 11, 19), status="Cancelled"),
            Booking(trek_id=treks_db[17].trek_id, user_id=regular_users[42].id, date_of_booking=datetime(2025, 2, 4), status="Completed", completion_details="Minor altitude sickness but completed"),
        ]
        db.session.add_all(bookings)
        db.session.commit()
