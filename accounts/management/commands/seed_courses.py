from django.core.management.base import BaseCommand


COURSES = [
    # ── UG (B.E) ──────────────────────────────────────────────────────────────
    {
        'name': 'Civil Engineering',
        'code': 'CE',
        'program_type': 'B.E',
        'level': 'UG',
        'duration_years': 4,
        'branches': 'Civil Engineering',
        'description': (
            'B.E Civil Engineering – 4 Year programme affiliated to Anna University, Chennai. '
            'Covers Structural Engineering, Environmental Engineering, Transportation Engineering, '
            'Geotechnical Engineering and Water Resources Engineering.'
        ),
    },
    {
        'name': 'Computer Science and Engineering',
        'code': 'CSE',
        'program_type': 'B.E',
        'level': 'UG',
        'duration_years': 4,
        'branches': 'Computer Science and Engineering',
        'description': (
            'B.E Computer Science and Engineering – 4 Year programme affiliated to Anna University, Chennai. '
            'Covers Data Structures, Algorithms, Operating Systems, Database Management, '
            'Computer Networks, Artificial Intelligence and Machine Learning.'
        ),
    },
    {
        'name': 'Electronics and Communication Engineering',
        'code': 'ECE',
        'program_type': 'B.E',
        'level': 'UG',
        'duration_years': 4,
        'branches': 'Electronics and Communication Engineering',
        'description': (
            'B.E Electronics and Communication Engineering – 4 Year programme affiliated to Anna University, Chennai. '
            'Covers VLSI Design, Embedded Systems, Signal Processing, Communication Systems and Microprocessors.'
        ),
    },
    {
        'name': 'Electrical and Electronics Engineering',
        'code': 'EEE',
        'program_type': 'B.E',
        'level': 'UG',
        'duration_years': 4,
        'branches': 'Electrical and Electronics Engineering',
        'description': (
            'B.E Electrical and Electronics Engineering – 4 Year programme affiliated to Anna University, Chennai. '
            'Covers Power Systems, Control Systems, Electric Machines, Power Electronics and Drives.'
        ),
    },
    {
        'name': 'Mechanical Engineering',
        'code': 'MECH',
        'program_type': 'B.E',
        'level': 'UG',
        'duration_years': 4,
        'branches': 'Mechanical Engineering',
        'description': (
            'B.E Mechanical Engineering – 4 Year programme affiliated to Anna University, Chennai. '
            'Covers Thermodynamics, Fluid Mechanics, Manufacturing Technology, Machine Design and CAD/CAM.'
        ),
    },
    {
        'name': 'Aeronautical Engineering',
        'code': 'AERO',
        'program_type': 'B.E',
        'level': 'UG',
        'duration_years': 4,
        'branches': 'Aeronautical Engineering',
        'description': (
            'B.E Aeronautical Engineering – 4 Year programme affiliated to Anna University, Chennai. '
            'Covers Aerodynamics, Aircraft Structures, Propulsion, Flight Mechanics and Avionics.'
        ),
    },
    # ── PG (M.E) ──────────────────────────────────────────────────────────────
    {
        'name': 'Computer Science and Engineering (PG)',
        'code': 'ME-CSE',
        'program_type': 'M.E',
        'level': 'PG',
        'duration_years': 2,
        'branches': 'Computer Science and Engineering',
        'description': (
            'M.E Computer Science and Engineering – 2 Year postgraduate programme affiliated to Anna University, Chennai. '
            'Specialization in Advanced Algorithms, Distributed Computing, Cloud Computing and Big Data Analytics.'
        ),
    },
    {
        'name': 'Aeronautical Engineering (PG)',
        'code': 'ME-AERO',
        'program_type': 'M.E',
        'level': 'PG',
        'duration_years': 2,
        'branches': 'Aeronautical Engineering',
        'description': (
            'M.E Aeronautical Engineering – 2 Year postgraduate programme affiliated to Anna University, Chennai. '
            'Specialization in Advanced Aerodynamics, Composite Materials, Spacecraft Technology and Avionics Systems.'
        ),
    },
    {
        'name': 'Applied Electronics',
        'code': 'ME-AE',
        'program_type': 'M.E',
        'level': 'PG',
        'duration_years': 2,
        'branches': 'Applied Electronics',
        'description': (
            'M.E Applied Electronics – 2 Year postgraduate programme affiliated to Anna University, Chennai. '
            'Specialization in VLSI Design, Embedded Systems Design, Signal Processing and Microelectronics.'
        ),
    },
    {
        'name': 'Manufacturing Engineering',
        'code': 'ME-MFGE',
        'program_type': 'M.E',
        'level': 'PG',
        'duration_years': 2,
        'branches': 'Manufacturing Engineering',
        'description': (
            'M.E Manufacturing Engineering – 2 Year postgraduate programme affiliated to Anna University, Chennai. '
            'Specialization in Advanced Manufacturing Processes, CNC Technology, CAD/CAM/CAE and Industrial Automation.'
        ),
    },
    {
        'name': 'Structural Engineering',
        'code': 'ME-SE',
        'program_type': 'M.E',
        'level': 'PG',
        'duration_years': 2,
        'branches': 'Structural Engineering',
        'description': (
            'M.E Structural Engineering – 2 Year postgraduate programme affiliated to Anna University, Chennai. '
            'Specialization in Advanced Structural Analysis, Finite Element Methods, Earthquake Engineering and Prestressed Concrete.'
        ),
    },
]


class Command(BaseCommand):
    help = 'Seed Anna University UG (B.E) and PG (M.E) course data'

    def handle(self, *args, **kwargs):
        from core.models import Course

        self.stdout.write(self.style.MIGRATE_HEADING('=== Seeding Anna University Course Data ===\n'))

        ug_count = 0
        pg_count = 0

        for c in COURSES:
            obj, created = Course.objects.get_or_create(
                code=c['code'],
                defaults={
                    'name': c['name'],
                    'program_type': c['program_type'],
                    'level': c['level'],
                    'duration_years': c['duration_years'],
                    'branches': c['branches'],
                    'description': c['description'],
                }
            )
            if created:
                label = 'UG' if c['level'] == 'UG' else 'PG'
                self.stdout.write(f"  [OK] {label} {c['program_type']} – {c['name']} ({c['code']})")
                if c['level'] == 'UG':
                    ug_count += 1
                else:
                    pg_count += 1
            else:
                self.stdout.write(f"  [SKIP] Already exists: {c['name']} ({c['code']})")

        self.stdout.write(self.style.SUCCESS(
            f'\n✅ Courses seeded! UG: {ug_count} | PG: {pg_count}'
        ))
