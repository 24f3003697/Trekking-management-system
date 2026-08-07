from datetime import datetime
from model import Booking, Staff, Trek, User, db

def seed_database():
    # 1. Admin
    if not User.query.filter_by(email="admin123@gmail.com").first():
        admin = User(
            email="admin123@gmail.com", name="Admin User",
            gender="Female", phone_number="9971220000", role="admin"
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
        User(name="Vikram Singh", email="vikram.staff@gmail.com", gender="M", phone_number="9000000101", role="staff", is_blacklist=False),
        User(name="Neha Gupta", email="neha.staff@gmail.com", gender="F", phone_number="9000000102", role="staff", is_blacklist=False),
        User(name="Rajat Sharma", email="rajat.staff@gmail.com", gender="M", phone_number="9000000103", role="staff", is_blacklist=False),
        User(name="Simran Kaur", email="simran.staff@gmail.com", gender="F", phone_number="9000000104", role="staff", is_blacklist=False),
        
        # Regular Users 
        User(name="Rohan Mehta", email="rohan@gmail.com", gender="M", phone_number="9000000005", role="user", is_blacklist=False),
        User(name="Anjali Verma", email="anjali@gmail.com", gender="F", phone_number="9000000006", role="user", is_blacklist=False),
        User(name="Karan Joshi", email="karan@gmail.com", gender="M", phone_number="9000000007", role="user", is_blacklist=False),
        User(name="Pooja Gupta", email="pooja@gmail.com", gender="F", phone_number="9000000008", role="user", is_blacklist=False),
        User(name="Harsh Patel", email="harsh@gmail.com", gender="M", phone_number="9000000009", role="user", is_blacklist=False), 
        User(name="Divya Kapoor", email="divya@gmail.com", gender="F", phone_number="9000000010", role="user", is_blacklist=False),
        User(name="Amit Kulkarni", email="amit.kulkarni13@gmail.com", gender="M", phone_number="9000000013", role="user", is_blacklist=False),
        User(name="Riya Kulkarni", email="riya.kulkarni1@gmail.com", gender="F", phone_number="9000000011", role="user", is_blacklist=False),
        User(name="Kavya Iyer", email="kavya.iyer0@gmail.com", gender="F", phone_number="9000000012", role="user", is_blacklist=False),
        User(name="Aarav Reddy", email="aarav.reddy2@gmail.com", gender="M", phone_number="9000000014", role="user", is_blacklist=True),
        User(name="Priya Kumar", email="priya.kumar3@gmail.com", gender="F", phone_number="9000000015", role="user", is_blacklist=False),
        User(name="Rishi Sharma", email="rishi.sharma4@gmail.com", gender="M", phone_number="9000000016", role="user", is_blacklist=False),
        User(name="Vihaan Sharma", email="vihaan.sharma5@gmail.com", gender="M", phone_number="9000000017", role="user", is_blacklist=False),
        User(name="Priya Bose", email="priya.bose6@gmail.com", gender="F", phone_number="9000000018", role="user", is_blacklist=False),
        User(name="Anjali Reddy", email="anjali.reddy8@gmail.com", gender="F", phone_number="9000000019", role="user", is_blacklist=False),
        User(name="Rudra Das", email="rudra.das9@gmail.com", gender="M", phone_number="9000000020", role="user", is_blacklist=False),
        User(name="Rishi Joshi", email="rishi.joshi10@gmail.com", gender="M", phone_number="9000000021", role="user", is_blacklist=False),
        User(name="Aditya Nair", email="aditya.nair11@gmail.com", gender="M", phone_number="9000000022", role="user", is_blacklist=False),
        User(name="Sai Kumar", email="sai.kumar12@gmail.com", gender="M", phone_number="9000000023", role="user", is_blacklist=False),
        User(name="Krish Mehta", email="krish.mehta14@gmail.com", gender="M", phone_number="9000000024", role="user", is_blacklist=False),
        User(name="Diya Verma", email="diya.verma15@gmail.com", gender="F", phone_number="9000000025", role="user", is_blacklist=False),
        User(name="Sneha Kapoor", email="sneha.kapoor16@gmail.com", gender="F", phone_number="9000000026", role="user", is_blacklist=False),
        User(name="Rajesh Nair", email="rajesh.nair17@gmail.com", gender="M", phone_number="9000000027", role="user", is_blacklist=False),
        User(name="Advait Rao", email="advait.rao18@gmail.com", gender="M", phone_number="9000000028", role="user", is_blacklist=False),
        User(name="Sanjay Rao", email="sanjay.rao19@gmail.com", gender="M", phone_number="9000000029", role="user", is_blacklist=False),
        User(name="Ishaan Gupta", email="ishaan.gupta20@gmail.com", gender="M", phone_number="9000000030", role="user", is_blacklist=False),
        User(name="Ojas Rao", email="ojas.rao22@gmail.com", gender="M", phone_number="9000000031", role="user", is_blacklist=False),
        User(name="Advait Bose", email="advait.bose23@gmail.com", gender="M", phone_number="9000000032", role="user", is_blacklist=False),
        User(name="Aaradhya Das", email="aaradhya.das24@gmail.com", gender="F", phone_number="9000000033", role="user", is_blacklist=False),
        User(name="Neha Menon", email="neha.menon28@gmail.com", gender="F", phone_number="9000000034", role="user", is_blacklist=False),
        User(name="Rahul Singh", email="rahul.singh29@gmail.com", gender="M", phone_number="9000000035", role="user", is_blacklist=False),
        User(name="Kabir Rao", email="kabir.rao31@gmail.com", gender="M", phone_number="9000000036", role="user", is_blacklist=False),
    ]

    for user in users_data:
        if not User.query.filter_by(email=user.email).first():
            user.password("123456")
            db.session.add(user)
    db.session.commit()

    # Assign staff profiles
    staff_users = User.query.filter_by(role='staff').all()
    if len(staff_users) >= 8:
        staff_members = [
            Staff(user_id=staff_users[0].id, year_of_experience="5", approval_status="Approved"),
            Staff(user_id=staff_users[1].id, year_of_experience="4", approval_status="Rejected"),
            Staff(user_id=staff_users[2].id, year_of_experience="7", approval_status="Approved"),
            Staff(user_id=staff_users[3].id, year_of_experience="3", approval_status="Pending"),
            Staff(user_id=staff_users[4].id, year_of_experience="6", approval_status="Approved"),
            Staff(user_id=staff_users[5].id, year_of_experience="2", approval_status="Approved"),
            Staff(user_id=staff_users[6].id, year_of_experience="8", approval_status="Approved"),
            Staff(user_id=staff_users[7].id, year_of_experience="5", approval_status="Approved"),
        ]
        db.session.add_all(staff_members)
        db.session.commit()

    # 3. Treks
    staff_id_1 = staff_users[0].id
    staff_id_2 = staff_users[2].id
    staff_id_3 = staff_users[4].id  
    staff_id_4 = staff_users[5].id  
    staff_id_5 = staff_users[6].id 
    staff_id_6 = staff_users[7].id 

    treks_db = [
        # Open Treks
        Trek(name="Kedarnath Trek", assigned_staff_id=staff_id_1, status="Open", slots=30, location="Uttarakhand", duration=6, price=15000, start_date=datetime(2026, 6, 1), end_date=datetime(2026, 6, 7)),
        Trek(name="Roopkund Trek", assigned_staff_id=staff_id_2, status="Open", slots=25, location="Uttarakhand", duration=8, price=18000, start_date=datetime(2026, 9, 10), end_date=datetime(2026, 9, 18)),
        Trek(name="Chadar Trek", assigned_staff_id=staff_id_3, status="Open", slots=20, location="Ladakh", duration=9, price=25000, start_date=datetime(2027, 1, 15), end_date=datetime(2027, 1, 24)),
        Trek(name="Valley of Flowers", assigned_staff_id=staff_id_4, status="Open", slots=40, location="Uttarakhand", duration=5, price=12000, start_date=datetime(2026, 8, 5), end_date=datetime(2026, 8, 10)),
        Trek(name="Brahmatal Trek", assigned_staff_id=None, status="Open", slots=25, location="Uttarakhand", duration=6, price=13000, start_date=datetime(2026, 12, 10), end_date=datetime(2026, 12, 16)),
        Trek(name="Goechala Trek", assigned_staff_id=staff_id_2, status="Open", slots=15, location="Sikkim", duration=10, price=20000, start_date=datetime(2026, 10, 5), end_date=datetime(2026, 10, 15)),
        Trek(name="Kuari Pass", assigned_staff_id=staff_id_1, status="Open", slots=20, location="Uttarakhand", duration=6, price=14000, start_date=datetime(2026, 11, 1), end_date=datetime(2026, 11, 7)),
        Trek(name="Sandakphu", assigned_staff_id=None, status="Open", slots=30, location="West Bengal", duration=7, price=16000, start_date=datetime(2026, 10, 20), end_date=datetime(2026, 10, 27)),
        Trek(name="Triund Trek", assigned_staff_id=staff_id_5, status="Open", slots=40, location="Himachal", duration=2, price=3000, start_date=datetime(2026, 5, 10), end_date=datetime(2026, 5, 12)),
        Trek(name="Kheerganga", assigned_staff_id=staff_id_6, status="Open", slots=35, location="Himachal", duration=3, price=4500, start_date=datetime(2026, 6, 20), end_date=datetime(2026, 6, 23)),
        Trek(name="Bali Pass Trek", assigned_staff_id=staff_id_1, status="Open", slots=20, location="Uttarakhand", duration=7, price=17000, start_date=datetime(2026, 7, 5), end_date=datetime(2026, 7, 12)),
        Trek(name="Kashmir Great Lakes", assigned_staff_id=None, status="Open", slots=18, location="Jammu & Kashmir", duration=7, price=19000, start_date=datetime(2026, 8, 15), end_date=datetime(2026, 8, 22)),
        Trek(name="Har Ki Dun", assigned_staff_id=staff_id_3, status="Open", slots=30, location="Uttarakhand", duration=7, price=11000, start_date=datetime(2026, 10, 1), end_date=datetime(2026, 10, 8)),
        Trek(name="Pin Parvati Pass", assigned_staff_id=staff_id_1, status="Open", slots=12, location="Himachal Pradesh", duration=10, price=22000, start_date=datetime(2026, 8, 10), end_date=datetime(2026, 8, 20)),
        Trek(name="Rupin Pass Trek", assigned_staff_id=staff_id_2, status="Open", slots=20, location="Uttarakhand", duration=8, price=18500, start_date=datetime(2026, 9, 1), end_date=datetime(2026, 9, 9)),
        Trek(name="Dayara Bugyal", assigned_staff_id=None, status="Open", slots=35, location="Uttarakhand", duration=4, price=8000, start_date=datetime(2026, 7, 20), end_date=datetime(2026, 7, 24)),
        Trek(name="Stok Kangri", assigned_staff_id=staff_id_1, status="Open", slots=10, location="Ladakh", duration=8, price=28000, start_date=datetime(2026, 7, 15), end_date=datetime(2026, 7, 23)),
        Trek(name="Tarsar Marsar Trek", assigned_staff_id=staff_id_2, status="Open", slots=20, location="Jammu & Kashmir", duration=7, price=16500, start_date=datetime(2026, 9, 5), end_date=datetime(2026, 9, 12)),
        Trek(name="Chopta Tungnath", assigned_staff_id=staff_id_5, status="Open", slots=25, location="Uttarakhand", duration=3, price=5500, start_date=datetime(2026, 5, 15), end_date=datetime(2026, 5, 18)),
        Trek(name="Kedarkantha Trek", assigned_staff_id=staff_id_1, status="Open", slots=30, location="Uttarakhand", duration=6, price=12500, start_date=datetime(2026, 12, 20), end_date=datetime(2026, 12, 26)),
        Trek(name="Pangarchulla Peak", assigned_staff_id=None, status="Open", slots=15, location="Uttarakhand", duration=7, price=19500, start_date=datetime(2026, 11, 10), end_date=datetime(2026, 11, 17)),
        Trek(name="Nag Tibba Trek", assigned_staff_id=staff_id_6, status="Open", slots=40, location="Uttarakhand", duration=2, price=3500, start_date=datetime(2026, 6, 10), end_date=datetime(2026, 6, 12)),
        Trek(name="Deoriatal Chandrashila", assigned_staff_id=staff_id_1, status="Open", slots=28, location="Uttarakhand", duration=4, price=7500, start_date=datetime(2026, 5, 25), end_date=datetime(2026, 5, 29)),
        Trek(name="Hampta Pass Trek", assigned_staff_id=staff_id_2, status="Open", slots=22, location="Himachal Pradesh", duration=5, price=13500, start_date=datetime(2026, 7, 1), end_date=datetime(2026, 7, 6)),
        Trek(name="Sar Pass Trek", assigned_staff_id=None, status="Open", slots=30, location="Himachal Pradesh", duration=5, price=11500, start_date=datetime(2026, 6, 5), end_date=datetime(2026, 6, 10)),
        Trek(name="Buran Ghati Trek", assigned_staff_id=staff_id_1, status="Open", slots=18, location="Himachal Pradesh", duration=7, price=17500, start_date=datetime(2026, 10, 12), end_date=datetime(2026, 10, 19)),
        Trek(name="Friendship Peak", assigned_staff_id=staff_id_2, status="Open", slots=10, location="Himachal Pradesh", duration=10, price=30000, start_date=datetime(2026, 9, 15), end_date=datetime(2026, 9, 25)),
        Trek(name="Dzongri Trek", assigned_staff_id=staff_id_4, status="Open", slots=20, location="Sikkim", duration=8, price=21000, start_date=datetime(2026, 11, 5), end_date=datetime(2026, 11, 13)),
        Trek(name="Singalila Ridge Trek", assigned_staff_id=staff_id_1, status="Open", slots=25, location="West Bengal", duration=6, price=14500, start_date=datetime(2026, 10, 25), end_date=datetime(2026, 10, 31)),
        Trek(name="Kanchenjunga Base Camp", assigned_staff_id=staff_id_2, status="Open", slots=12, location="Sikkim", duration=16, price=38000, start_date=datetime(2026, 9, 20), end_date=datetime(2026, 10, 6)),
        
        # Closed
        Trek(name="Hampta Pass", assigned_staff_id=None, status="Closed", slots=25, location="Himachal", duration=5, price=14000, start_date=datetime(2026, 7, 10), end_date=datetime(2026, 7, 15)),
        Trek(name="Markha Valley", assigned_staff_id=staff_id_2, status="Closed", slots=15, location="Ladakh", duration=8, price=22000, start_date=datetime(2026, 8, 20), end_date=datetime(2026, 8, 28)),
        
        # Completed 
        Trek(name="Everest Base Camp", assigned_staff_id=staff_id_1, status="Completed", slots=15, location="Nepal", duration=14, price=45000, start_date=datetime(2025, 4, 10), end_date=datetime(2025, 4, 24)),
        Trek(name="Annapurna Circuit", assigned_staff_id=None, status="Completed", slots=20, location="Nepal", duration=16, price=42000, start_date=datetime(2025, 10, 1), end_date=datetime(2025, 10, 17)),

        # Ongoing 
        Trek(name="Bali Pass Expedition", assigned_staff_id=staff_id_1, status="Ongoing", slots=20, location="Uttarakhand", difficulty_level="difficult", duration=7, price=17000, start_date=datetime(2026, 7, 5), end_date=datetime(2026, 7, 12)),
        Trek(name="Kashmir Lakes Traverse", assigned_staff_id=staff_id_2, status="Ongoing", slots=18, location="Jammu & Kashmir", difficulty_level="moderate", duration=7, price=19000, start_date=datetime(2026, 8, 1), end_date=datetime(2026, 8, 8)),
        Trek(name="Stok Kangri Summit", assigned_staff_id=staff_id_3, status="Ongoing", slots=10, location="Ladakh", difficulty_level="difficult", duration=8, price=28000, start_date=datetime(2026, 7, 15), end_date=datetime(2026, 7, 23)),
    ]

    db.session.add_all(treks_db)
    db.session.commit()

    # 4. Bookings
    regular_users = User.query.filter_by(role='user').all()
    
    if len(regular_users) >= 4 and len(treks_db) >= 37:
        bookings = [
            # Active bookings for Open treks 
            Booking(trek_id=treks_db[0].trek_id, user_id=regular_users[0].id, date_of_booking=datetime(2026, 1, 15), status="Booked"),
            Booking(trek_id=treks_db[1].trek_id, user_id=regular_users[1].id, date_of_booking=datetime(2026, 2, 20), status="Booked"),
            Booking(trek_id=treks_db[2].trek_id, user_id=regular_users[2].id, date_of_booking=datetime(2026, 1, 10), status="Booked"),
            Booking(trek_id=treks_db[3].trek_id, user_id=regular_users[3].id, date_of_booking=datetime(2026, 4, 10), status="Booked"),
            Booking(trek_id=treks_db[4].trek_id, user_id=regular_users[4].id, date_of_booking=datetime(2026, 2, 11), status="Booked"),
            Booking(trek_id=treks_db[5].trek_id, user_id=regular_users[5].id, date_of_booking=datetime(2026, 3, 1), status="Booked"),
            Booking(trek_id=treks_db[6].trek_id, user_id=regular_users[6].id, date_of_booking=datetime(2026, 3, 5), status="Booked"),
            Booking(trek_id=treks_db[7].trek_id, user_id=regular_users[7].id, date_of_booking=datetime(2026, 1, 20), status="Booked"),
            Booking(trek_id=treks_db[8].trek_id, user_id=regular_users[8].id, date_of_booking=datetime(2026, 3, 22), status="Booked"),
            Booking(trek_id=treks_db[9].trek_id, user_id=regular_users[9].id, date_of_booking=datetime(2026, 4, 1), status="Booked"),
            Booking(trek_id=treks_db[0].trek_id, user_id=regular_users[10].id, date_of_booking=datetime(2026, 5, 2), status="Booked"),
            Booking(trek_id=treks_db[1].trek_id, user_id=regular_users[11].id, date_of_booking=datetime(2026, 6, 3), status="Booked"),
            Booking(trek_id=treks_db[2].trek_id, user_id=regular_users[12].id, date_of_booking=datetime(2026, 1, 25), status="Booked"),
            Booking(trek_id=treks_db[3].trek_id, user_id=regular_users[13].id, date_of_booking=datetime(2026, 2, 25), status="Booked"),
            Booking(trek_id=treks_db[4].trek_id, user_id=regular_users[14].id, date_of_booking=datetime(2026, 3, 26), status="Booked"),
            Booking(trek_id=treks_db[5].trek_id, user_id=regular_users[15].id, date_of_booking=datetime(2026, 4, 5), status="Booked"),
            Booking(trek_id=treks_db[6].trek_id, user_id=regular_users[16].id, date_of_booking=datetime(2026, 5, 6), status="Booked"),
            Booking(trek_id=treks_db[7].trek_id, user_id=regular_users[17].id, date_of_booking=datetime(2026, 6, 7), status="Booked"),
            Booking(trek_id=treks_db[8].trek_id, user_id=regular_users[18].id, date_of_booking=datetime(2026, 1, 28), status="Booked"),
            
            # Cancelled bookings
            Booking(trek_id=treks_db[0].trek_id, user_id=regular_users[19].id, date_of_booking=datetime(2026, 1, 5), status="Cancelled"),
            Booking(trek_id=treks_db[2].trek_id, user_id=regular_users[20].id, date_of_booking=datetime(2026, 2, 1), status="Cancelled"),
            Booking(trek_id=treks_db[4].trek_id, user_id=regular_users[21].id, date_of_booking=datetime(2026, 1, 15), status="Cancelled"),
            Booking(trek_id=treks_db[6].trek_id, user_id=regular_users[22].id, date_of_booking=datetime(2026, 1, 2), status="Cancelled"),
            Booking(trek_id=treks_db[8].trek_id, user_id=regular_users[23].id, date_of_booking=datetime(2026, 2, 5), status="Cancelled"),
            Booking(trek_id=treks_db[9].trek_id, user_id=regular_users[24].id, date_of_booking=datetime(2026, 3, 10), status="Cancelled"),

            # Ongoing bookings for Ongoing treks 
            Booking(trek_id=treks_db[34].trek_id, user_id=regular_users[25].id, date_of_booking=datetime(2026, 7, 5),  status="Ongoing"),
            Booking(trek_id=treks_db[34].trek_id, user_id=regular_users[26].id, date_of_booking=datetime(2026, 7, 5),  status="Ongoing"),
            Booking(trek_id=treks_db[34].trek_id, user_id=regular_users[4].id,  date_of_booking=datetime(2026, 7, 6),  status="Ongoing"),
            Booking(trek_id=treks_db[35].trek_id, user_id=regular_users[27].id, date_of_booking=datetime(2026, 8, 1),  status="Ongoing"),
            Booking(trek_id=treks_db[35].trek_id, user_id=regular_users[28].id, date_of_booking=datetime(2026, 8, 1),  status="Ongoing"),
            Booking(trek_id=treks_db[35].trek_id, user_id=regular_users[5].id,  date_of_booking=datetime(2026, 8, 2),  status="Ongoing"),
            Booking(trek_id=treks_db[36].trek_id, user_id=regular_users[6].id,  date_of_booking=datetime(2026, 7, 15), status="Ongoing"),
            Booking(trek_id=treks_db[36].trek_id, user_id=regular_users[7].id,  date_of_booking=datetime(2026, 7, 15), status="Ongoing"),
            Booking(trek_id=treks_db[36].trek_id, user_id=regular_users[29].id, date_of_booking=datetime(2026, 7, 16), status="Ongoing"),
            Booking(trek_id=treks_db[36].trek_id, user_id=regular_users[8].id,  date_of_booking=datetime(2026, 7, 16), status="Ongoing"),
            
            # Completed bookings for Completed treks 
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[1].id, date_of_booking=datetime(2025, 1, 10), status="Completed"),
            Booking(trek_id=treks_db[33].trek_id, user_id=regular_users[2].id, date_of_booking=datetime(2025, 6, 15), status="Completed"),
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[3].id, date_of_booking=datetime(2025, 5, 20), status="Completed"),
            Booking(trek_id=treks_db[33].trek_id, user_id=regular_users[0].id, date_of_booking=datetime(2025, 2, 5), status="Completed"),
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[22].id, date_of_booking=datetime(2025, 6, 20), status="Completed"),
            Booking(trek_id=treks_db[33].trek_id, user_id=regular_users[23].id, date_of_booking=datetime(2025, 5, 25), status="Completed"),
            Booking(trek_id=treks_db[32].trek_id, user_id=regular_users[24].id, date_of_booking=datetime(2025, 1, 20), status="Completed"),
            Booking(trek_id=treks_db[33].trek_id, user_id=regular_users[25].id, date_of_booking=datetime(2025, 6, 25), status="Completed"),
        ]
        db.session.add_all(bookings)
        db.session.commit()
