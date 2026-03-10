from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import random
from datetime import date, timedelta

User = get_user_model()


BRANCHES = ['Computer Science Engineering', 'Electronics & Communication', 'Mechanical Engineering', 'Civil Engineering', 'Electrical Engineering']

FIRST_NAMES = [
    'Arun', 'Bala', 'Chitra', 'Divya', 'Elan',
    'Geetha', 'Harish', 'Indira', 'Jagadish', 'Kavitha',
    'Lokesh', 'Meena', 'Naveen', 'Oviya', 'Praveen',
    'Ranjith', 'Saranya', 'Thilak', 'Usha', 'Vignesh',
]
LAST_NAMES = [
    'Kumar', 'Raj', 'Devi', 'Selvan', 'Murugan',
    'Krishnan', 'Sundaram', 'Rajan', 'Mani', 'Perumal',
    'Shankar', 'Balasubramanian', 'Natarajan', 'Pandian', 'Subramanian',
]

DEPARTMENTS = ['Computer Science', 'Electronics', 'Mechanical', 'Civil', 'Electrical', 'Mathematics', 'Physics', 'Chemistry']
DESIGNATIONS = ['Professor', 'Associate Professor', 'Assistant Professor', 'Lecturer', 'Senior Lecturer', 'HOD', 'Lab Assistant']

STUDENT_TYPES_DIST = ['Regular', 'Regular', 'Regular', 'Hostel', 'Irregular']  # weighted


def random_dob():
    today = date.today()
    delta = random.randint(18*365, 25*365)
    return today - timedelta(days=delta)


def random_date_past(days=180):
    today = date.today()
    return today - timedelta(days=random.randint(10, days))


class Command(BaseCommand):
    help = 'Seed sample student, staff, and fee data'

    def handle(self, *args, **kwargs):
        from students.models import StudentProfile
        from staff.models import StaffProfile
        from fees.models import FeeDetail

        self.stdout.write(self.style.MIGRATE_HEADING('=== Seeding Sample Data ==='))

        year_labels = [('1', 'First'), ('2', 'Second'), ('3', 'Third'), ('4', 'Final')]
        student_profiles = []
        student_count = 0

        for year_code, year_label in year_labels:
            for i in range(1, 6):  # 5 students per year
                fn = FIRST_NAMES[student_count % len(FIRST_NAMES)]
                ln = LAST_NAMES[student_count % len(LAST_NAMES)]
                username = f"student_{year_code}_{i}_{fn.lower()}"
                email = f"{username}@scet.edu.in"
                reg_no = f"22CSE{year_code}{student_count+1:03d}"
                stype = STUDENT_TYPES_DIST[i % len(STUDENT_TYPES_DIST)]
                is_transport = random.choice([True, False])

                # Create user
                if User.objects.filter(username=username).exists():
                    self.stdout.write(f"  [SKIP] User {username} already exists")
                    profile = StudentProfile.objects.get(user__username=username)
                    student_profiles.append(profile)
                    student_count += 1
                    continue

                user = User.objects.create_user(
                    username=username,
                    email=email,
                    first_name=fn,
                    last_name=ln,
                    password='Student@123',
                    is_student=True,
                )
                profile = StudentProfile.objects.create(
                    user=user,
                    register_number=reg_no,
                    dob=random_dob(),
                    branch=random.choice(BRANCHES),
                    year=year_code,
                    student_type=stype,
                    is_transport_student=is_transport,
                    father_name=f"Mr. {FIRST_NAMES[(student_count+5) % len(FIRST_NAMES)]} {ln}",
                    contact_number=f"9{random.randint(100000000, 999999999)}",
                    address=f"No. {random.randint(1,99)}, {ln} Street, Coimbatore, Tamil Nadu",
                )
                student_profiles.append(profile)
                student_count += 1
                self.stdout.write(f"  [OK] Student {year_label} Year: {fn} {ln} ({reg_no}) [{stype}]")

        # ── 15 Staff ──────────────────────────────────────────────────────────
        self.stdout.write(self.style.MIGRATE_HEADING('\n--- Seeding Staff ---'))
        for i in range(1, 16):
            fn = FIRST_NAMES[(i + 5) % len(FIRST_NAMES)]
            ln = LAST_NAMES[(i + 3) % len(LAST_NAMES)]
            username = f"staff_{i}_{fn.lower()}"
            emp_id = f"SCET{i:04d}"

            if User.objects.filter(username=username).exists():
                self.stdout.write(f"  [SKIP] Staff {username} already exists")
                continue

            user = User.objects.create_user(
                username=username,
                email=f"{username}@scet.edu.in",
                first_name=fn,
                last_name=ln,
                password='Staff@123',
                is_staff_member=True,
            )
            StaffProfile.objects.create(
                user=user,
                employee_id=emp_id,
                department=DEPARTMENTS[i % len(DEPARTMENTS)],
                designation=DESIGNATIONS[i % len(DESIGNATIONS)],
                contact_number=f"9{random.randint(100000000, 999999999)}",
            )
            self.stdout.write(f"  [OK] Staff: {fn} {ln} ({emp_id})")

        # ── 10 Regular student fee records ────────────────────────────────────
        self.stdout.write(self.style.MIGRATE_HEADING('\n--- Seeding Regular Student Fee Records ---'))
        regular_students = [s for s in student_profiles if s.student_type in ('Regular', 'Hostel')][:10]

        for student in regular_students:
            if FeeDetail.objects.filter(student=student).exists():
                self.stdout.write(f"  [SKIP] Fee for {student} already exists")
                continue

            hostel = 25000 if student.student_type == 'Hostel' else 0
            transport = 5000 if student.is_transport_student else 0
            status = random.choice(['Paid', 'Paid', 'Pending'])
            paid_on = random_date_past() if status == 'Paid' else None

            FeeDetail.objects.create(
                student=student,
                semester_fee=15000,
                lab_fee=2000,
                hostel_fee=hostel,
                transport_fee=transport,
                fine=0,
                other_fee=0,
                due_date=date.today() + timedelta(days=30),
                status=status,
                paid_on=paid_on,
            )
            self.stdout.write(f"  [OK] Fee [{status}]: {student.user.get_full_name()} ({student.student_type})")

        # ── 10 Irregular student fee records ─────────────────────────────────
        self.stdout.write(self.style.MIGRATE_HEADING('\n--- Seeding Irregular Student Fee Records ---'))
        irregular_students = [s for s in student_profiles if s.student_type == 'Irregular']

        # If we don't have 10 irregular, pad with regular ones
        if len(irregular_students) < 10:
            remaining = [s for s in student_profiles if s not in irregular_students and s not in regular_students]
            irregular_students += remaining[:10 - len(irregular_students)]

        for student in irregular_students[:10]:
            if FeeDetail.objects.filter(student=student).exists():
                self.stdout.write(f"  [SKIP] Fee for {student} already exists")
                continue

            fine_amt = random.choice([0, 0, 500, 1000])
            status = random.choice(['Paid', 'Pending', 'Pending'])
            paid_on = random_date_past() if status == 'Paid' else None

            FeeDetail.objects.create(
                student=student,
                semester_fee=15000,
                lab_fee=0,
                hostel_fee=0,
                transport_fee=0,
                fine=fine_amt,
                other_fee=500,
                due_date=date.today() + timedelta(days=30),
                status=status,
                paid_on=paid_on,
            )
            self.stdout.write(f"  [OK] Fee [{status}]: {student.user.get_full_name()} (Irregular, Fine: {fine_amt})")

        self.stdout.write(self.style.SUCCESS('\n✅ Sample data seeded successfully!'))
        self.stdout.write(f"   Students: {student_count}")
        self.stdout.write(f"   Staff: up to 15")
        self.stdout.write(f"   Fee Records: up to 20")
