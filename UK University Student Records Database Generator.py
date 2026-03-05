import sqlite3
import random
from datetime import datetime, timedelta

random.seed(77)

# ============================================================================
# REFERENCE DATA
# ============================================================================

FIRST_NAMES_MALE = [
    "Oliver", "George", "Arthur", "Noah", "Muhammad", "Leo", "Oscar",
    "Harry", "Jack", "Henry", "Charlie", "Freddie", "Thomas", "Alfie",
    "James", "William", "Daniel", "Ethan", "Lucas", "Matthew",
    "Samuel", "Joseph", "David", "Benjamin", "Ryan", "Liam", "Dylan",
    "Nathan", "Connor", "Callum", "Mohammed", "Ali", "Hassan", "Raj",
    "Vikram", "Chen", "Wei", "Patrick", "Sean", "Rory"
]

FIRST_NAMES_FEMALE = [
    "Olivia", "Amelia", "Isla", "Ava", "Ivy", "Freya", "Lily",
    "Florence", "Mia", "Sophie", "Ella", "Grace", "Phoebe", "Emily",
    "Scarlett", "Charlotte", "Jessica", "Hannah", "Lucy", "Eleanor",
    "Ruby", "Alice", "Isabelle", "Daisy", "Fatima", "Aisha", "Priya",
    "Ananya", "Mei", "Niamh", "Aoife", "Zara", "Layla", "Maryam",
    "Emma", "Sarah", "Rachel", "Laura", "Victoria", "Elizabeth"
]

LAST_NAMES = [
    "Smith", "Jones", "Williams", "Taylor", "Brown", "Davies", "Evans",
    "Wilson", "Thomas", "Roberts", "Johnson", "Lewis", "Walker",
    "Wood", "Thompson", "White", "Watson", "Jackson", "Wright", "Green",
    "Harris", "Cooper", "King", "Lee", "Martin", "Clarke", "Morgan",
    "Hughes", "Edwards", "Hill", "Moore", "Clark", "Harrison",
    "Patel", "Khan", "Singh", "Ahmed", "Ali", "Hussain", "Chen",
    "Wang", "Li", "O'Brien", "Murphy", "Kelly", "Kowalski", "Nowak"
]

NATIONALITIES = [
    "British", "Irish", "Chinese", "Indian", "Nigerian", "Pakistani",
    "Polish", "Romanian", "American", "French", "German", "Italian",
    "Spanish", "Greek", "Malaysian", "Singaporean", "Saudi Arabian",
    "Emirati", "Kenyan", "Ghanaian", "Canadian", "Australian",
    "Japanese", "South Korean", "Brazilian", "Turkish"
]
NATIONALITY_WEIGHTS = [
    40, 4, 8, 7, 5, 4, 3, 2, 3, 2, 2, 2, 2, 1, 2, 1, 2, 1,
    1, 1, 1, 1, 1, 1, 1, 1
]

GENDERS = ["Male", "Female", "Non-binary", "Prefer not to say"]
GENDER_WEIGHTS = [47, 48, 3, 2]

# Departments and their courses
DEPARTMENTS = {
    "Computer Science": [
        "BSc Computer Science", "BSc Software Engineering",
        "BSc Cyber Security", "MSc Data Science",
        "MSc Artificial Intelligence"
    ],
    "Business": [
        "BA Business Management", "BSc Accounting and Finance",
        "MBA Business Administration", "MSc Marketing",
        "BA Economics"
    ],
    "Engineering": [
        "BEng Mechanical Engineering", "BEng Electrical Engineering",
        "MEng Civil Engineering", "MSc Aerospace Engineering",
        "BEng Biomedical Engineering"
    ],
    "Health Sciences": [
        "BSc Nursing", "BSc Physiotherapy", "BSc Pharmacy",
        "MSc Public Health", "BSc Biomedical Science"
    ],
    "Arts and Humanities": [
        "BA English Literature", "BA History", "BA Philosophy",
        "MA Creative Writing", "BA Fine Art"
    ],
    "Natural Sciences": [
        "BSc Biology", "BSc Chemistry", "BSc Physics",
        "MSc Environmental Science", "BSc Mathematics"
    ]
}

STUDY_MODES = ["Full-time", "Part-time", "Distance"]
STUDY_MODE_WEIGHTS = [70, 20, 10]

CAMPUSES = ["Main Campus", "City Campus", "Science Park", "Online"]

ASSESSMENT_TYPES = [
    "Exam", "Coursework", "Presentation", "Lab Report",
    "Dissertation", "Group Project", "Portfolio", "Viva"
]
ASSESSMENT_TYPE_WEIGHTS = [25, 30, 8, 10, 5, 10, 7, 5]

DEGREE_CLASSIFICATIONS = [
    "First Class", "Upper Second", "Lower Second", "Third Class", "Fail"
]

DIFFICULTY_LEVELS = ["Foundation", "Intermediate", "Advanced", "Expert"]
DIFFICULTY_WEIGHTS = [15, 35, 35, 15]

ACADEMIC_STANDING = ["Excellent", "Good", "Satisfactory",
                     "At Risk", "Academic Probation"]
STANDING_WEIGHTS = [20, 35, 25, 12, 8]

BOOK_CATEGORIES = [
    "Textbook", "Reference", "Journal", "Fiction",
    "Periodical", "Thesis", "Digital Resource"
]


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def generate_student_dob():
    """Generate DOB for university student (age 18-55)."""
    today = datetime(2026, 2, 1)
    age_group = random.choices(
        ["young", "mature", "senior"],
        weights=[70, 25, 5], k=1)[0]
    if age_group == "young":
        age_days = random.randint(18 * 365, 24 * 365)
    elif age_group == "mature":
        age_days = random.randint(25 * 365, 40 * 365)
    else:
        age_days = random.randint(41 * 365, 55 * 365)
    return (today - timedelta(days=age_days)).strftime("%Y-%m-%d")


def generate_student_id():
    """Generate a realistic UK university student ID."""
    year = random.choice(["21", "22", "23", "24", "25"])
    number = random.randint(100000, 999999)
    return f"{year}{number}"


def generate_tuition_fee(nationality, course_name, study_mode):
    """Generate tuition fee in GBP (RATIO data)."""
    is_postgrad = any(prefix in course_name
                      for prefix in ["MSc", "MBA", "MA", "MEng"])
    is_international = nationality != "British" and nationality != "Irish"

    if is_international:
        base = random.randint(18000, 32000) if is_postgrad \
            else random.randint(15000, 26000)
    else:
        base = random.randint(9000, 12000) if is_postgrad \
            else 9250  # UK regulated fee

    if study_mode == "Part-time":
        base = int(base * 0.5)
    elif study_mode == "Distance":
        base = int(base * 0.6)

    return float(base)


def generate_mark(assessment_type):
    """Generate assessment mark 0-100 (RATIO data)."""
    if assessment_type == "Dissertation":
        return round(random.triangular(30, 90, 62), 1)
    elif assessment_type == "Exam":
        return round(random.triangular(15, 95, 55), 1)
    elif assessment_type == "Coursework":
        return round(random.triangular(25, 95, 60), 1)
    else:
        return round(random.triangular(20, 95, 58), 1)


def generate_enrolment_date():
    """Generate enrolment date (September intake primarily)."""
    year = random.choice([2021, 2022, 2023, 2024, 2025])
    month = random.choices([9, 1, 6],
                            weights=[75, 20, 5], k=1)[0]
    day = random.randint(1, 28)
    return datetime(year, month, day).strftime("%Y-%m-%d")


# ============================================================================
# DATABASE CREATION
# ============================================================================

def create_database(db_path="university_records.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    print("Creating tables...")

    # TABLE: courses
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            course_id       INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name     TEXT    NOT NULL UNIQUE,       -- NOMINAL
            department      TEXT    NOT NULL,              -- NOMINAL
            credit_points   INTEGER NOT NULL               -- RATIO
                            CHECK(credit_points > 0),
            duration_years  INTEGER NOT NULL               -- RATIO
                            CHECK(duration_years > 0),
            difficulty_level TEXT   NOT NULL               -- ORDINAL
                            CHECK(difficulty_level IN 
                            ('Foundation','Intermediate','Advanced','Expert')),
            campus          TEXT    NOT NULL               -- NOMINAL
        );
    """)

    # TABLE: students (1200+ rows)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id      TEXT    PRIMARY KEY,
            course_id       INTEGER NOT NULL,              -- FK
            first_name      TEXT    NOT NULL,
            last_name       TEXT    NOT NULL,
            date_of_birth   TEXT    NOT NULL,              -- INTERVAL
            gender          TEXT    NOT NULL,              -- NOMINAL
            nationality     TEXT    NOT NULL,              -- NOMINAL
            study_mode      TEXT    NOT NULL               -- NOMINAL
                            CHECK(study_mode IN 
                            ('Full-time','Part-time','Distance')),
            enrolment_date  TEXT    NOT NULL,              -- INTERVAL
            tuition_fee_gbp REAL   NOT NULL                -- RATIO
                            CHECK(tuition_fee_gbp >= 0),
            academic_standing TEXT  NOT NULL               -- ORDINAL
                            CHECK(academic_standing IN 
                            ('Excellent','Good','Satisfactory',
                             'At Risk','Academic Probation')),
            FOREIGN KEY (course_id) REFERENCES courses(course_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: modules
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS modules (
            module_id       INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id       INTEGER NOT NULL,              -- FK
            module_name     TEXT    NOT NULL,
            module_code     TEXT    NOT NULL UNIQUE,
            credit_value    INTEGER NOT NULL               -- RATIO
                            CHECK(credit_value > 0),
            contact_hours   INTEGER NOT NULL               -- RATIO
                            CHECK(contact_hours >= 0),
            semester        INTEGER NOT NULL               -- ORDINAL
                            CHECK(semester BETWEEN 1 AND 6),
            FOREIGN KEY (course_id) REFERENCES courses(course_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: assessments
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assessments (
            assessment_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            module_id       INTEGER NOT NULL,              -- FK
            student_id      TEXT    NOT NULL,              -- FK
            assessment_type TEXT    NOT NULL,              -- NOMINAL
            assessment_date TEXT    NOT NULL,              -- INTERVAL
            mark            REAL    NOT NULL               -- RATIO
                            CHECK(mark BETWEEN 0 AND 100),
            feedback_score  INTEGER                        -- ORDINAL
                            CHECK(feedback_score BETWEEN 1 AND 5),
            degree_classification TEXT NOT NULL            -- ORDINAL
                            CHECK(degree_classification IN 
                            ('First Class','Upper Second','Lower Second',
                             'Third Class','Fail')),
            FOREIGN KEY (module_id) REFERENCES modules(module_id)
                ON DELETE CASCADE ON UPDATE CASCADE,
            FOREIGN KEY (student_id) REFERENCES students(student_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: library_usage (COMPOUND KEY)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS library_usage (
            student_id      TEXT    NOT NULL,              -- FK
            loan_date       TEXT    NOT NULL,              -- INTERVAL
            book_category   TEXT    NOT NULL,              -- NOMINAL
            return_date     TEXT,                          -- INTERVAL (nullable)
            fine_gbp        REAL    NOT NULL DEFAULT 0     -- RATIO
                            CHECK(fine_gbp >= 0),
            satisfaction_rating INTEGER                    -- ORDINAL
                            CHECK(satisfaction_rating BETWEEN 1 AND 10),
            PRIMARY KEY (student_id, loan_date),           -- COMPOUND KEY
            FOREIGN KEY (student_id) REFERENCES students(student_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: student_feedback
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student_feedback (
            feedback_id     INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id      TEXT    NOT NULL,              -- FK
            module_id       INTEGER NOT NULL,              -- FK
            teaching_rating INTEGER NOT NULL               -- ORDINAL
                            CHECK(teaching_rating BETWEEN 1 AND 10),
            content_rating  INTEGER NOT NULL               -- ORDINAL
                            CHECK(content_rating BETWEEN 1 AND 10),
            facilities_rating INTEGER NOT NULL             -- ORDINAL
                            CHECK(facilities_rating BETWEEN 1 AND 10),
            overall_satisfaction INTEGER NOT NULL          -- ORDINAL
                            CHECK(overall_satisfaction BETWEEN 1 AND 10),
            submission_date TEXT    NOT NULL,              -- INTERVAL
            comments        TEXT,
            FOREIGN KEY (student_id) REFERENCES students(student_id)
                ON DELETE CASCADE ON UPDATE CASCADE,
            FOREIGN KEY (module_id) REFERENCES modules(module_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    print("Inserting data...")

    # --- Insert Courses ---
    course_id = 1
    course_map = {}
    for dept, courses in DEPARTMENTS.items():
        for course_name in courses:
            is_postgrad = any(p in course_name
                              for p in ["MSc", "MBA", "MA", "MEng"])
            credits = 180 if is_postgrad else 360
            duration = random.choice([1, 2]) if is_postgrad \
                else random.choice([3, 4])
            difficulty = random.choices(
                DIFFICULTY_LEVELS, weights=DIFFICULTY_WEIGHTS, k=1)[0]
            campus = random.choice(CAMPUSES)

            cursor.execute("""
                INSERT INTO courses (course_name, department,
                credit_points, duration_years, difficulty_level, campus)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (course_name, dept, credits, duration, difficulty, campus))
            course_map[course_id] = (course_name, dept)
            course_id += 1

    course_ids = list(course_map.keys())

    # --- Insert Students (1200) ---
    num_students = 1200
    student_id_list = []
    used_ids = set()

    for i in range(num_students):
        sid = generate_student_id()
        while sid in used_ids:
            sid = generate_student_id()
        used_ids.add(sid)
        student_id_list.append(sid)

        cid = random.choice(course_ids)
        course_name = course_map[cid][0]
        gender = random.choices(GENDERS, weights=GENDER_WEIGHTS, k=1)[0]

        if gender == "Male":
            first_name = random.choice(FIRST_NAMES_MALE)
        elif gender == "Female":
            first_name = random.choice(FIRST_NAMES_FEMALE)
        else:
            first_name = random.choice(
                FIRST_NAMES_MALE + FIRST_NAMES_FEMALE)

        last_name = random.choice(LAST_NAMES)
        dob = generate_student_dob()
        nationality = random.choices(
            NATIONALITIES, weights=NATIONALITY_WEIGHTS, k=1)[0]
        study_mode = random.choices(
            STUDY_MODES, weights=STUDY_MODE_WEIGHTS, k=1)[0]
        enrolment = generate_enrolment_date()
        fee = generate_tuition_fee(nationality, course_name, study_mode)
        standing = random.choices(
            ACADEMIC_STANDING, weights=STANDING_WEIGHTS, k=1)[0]

        cursor.execute("""
            INSERT INTO students (student_id, course_id, first_name,
            last_name, date_of_birth, gender, nationality, study_mode,
            enrolment_date, tuition_fee_gbp, academic_standing)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (sid, cid, first_name, last_name, dob, gender,
              nationality, study_mode, enrolment, fee, standing))

    # --- Insert Modules ---
    MODULE_PREFIXES = {
        "Computer Science": ["CS", "Programming", "Database", "Networks",
                              "AI", "Security", "Web Dev", "Cloud"],
        "Business": ["BUS", "Finance", "Marketing", "Strategy",
                      "Operations", "HR", "Economics", "Analytics"],
        "Engineering": ["ENG", "Mechanics", "Thermodynamics", "Materials",
                         "Design", "CAD", "Electronics", "Structures"],
        "Health Sciences": ["HS", "Anatomy", "Pharmacology", "Clinical",
                             "Research Methods", "Ethics", "Pathology"],
        "Arts and Humanities": ["AH", "Literary Theory", "Modern History",
                                 "Philosophy", "Creative Practice", "Media"],
        "Natural Sciences": ["NS", "Organic Chemistry", "Quantum",
                              "Ecology", "Statistics", "Calculus", "Lab"]
    }

    module_count = 0
    for cid in course_ids:
        dept = course_map[cid][1]
        prefixes = MODULE_PREFIXES.get(dept, ["MOD"])
        num_modules = random.randint(6, 10)

        for m in range(num_modules):
            mod_name = f"{random.choice(prefixes)} {m + 1}"
            mod_code = f"{dept[:3].upper()}{cid:02d}{m + 1:02d}"
            credit_val = random.choice([15, 20, 30])
            contact_hrs = random.randint(20, 60)
            semester = random.randint(1, 6)
            module_count += 1

            cursor.execute("""
                INSERT INTO modules (course_id, module_name, module_code,
                credit_value, contact_hours, semester)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (cid, mod_name, mod_code, credit_val,
                  contact_hrs, semester))

    cursor.execute("SELECT module_id FROM modules")
    module_ids = [r[0] for r in cursor.fetchall()]

    # --- Insert Assessments (5000) ---
    for i in range(5000):
        mod_id = random.choice(module_ids)
        sid = random.choice(student_id_list)
        a_type = random.choices(
            ASSESSMENT_TYPES, weights=ASSESSMENT_TYPE_WEIGHTS, k=1)[0]
        a_date = (datetime(2022, 1, 1) +
                  timedelta(days=random.randint(0, 1400))
                  ).strftime("%Y-%m-%d")
        mark = generate_mark(a_type)

        if mark >= 70:
            classification = "First Class"
        elif mark >= 60:
            classification = "Upper Second"
        elif mark >= 50:
            classification = "Lower Second"
        elif mark >= 40:
            classification = "Third Class"
        else:
            classification = "Fail"

        feedback = random.choices(
            list(range(1, 6)),
            weights=[5, 10, 25, 35, 25], k=1)[0] \
            if random.random() < 0.75 else None

        cursor.execute("""
            INSERT INTO assessments (module_id, student_id,
            assessment_type, assessment_date, mark, feedback_score,
            degree_classification)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (mod_id, sid, a_type, a_date, mark, feedback,
              classification))

    # --- Insert Library Usage (Compound Key) ---
    library_records = set()
    library_students = random.sample(
        student_id_list, k=int(num_students * 0.6))

    for sid in library_students:
        num_loans = random.choices(
            [1, 2, 3, 4, 5, 6],
            weights=[20, 25, 25, 15, 10, 5], k=1)[0]

        for _ in range(num_loans):
            loan_date = (datetime(2022, 1, 1) +
                         timedelta(days=random.randint(0, 1400))
                         ).strftime("%Y-%m-%d")

            if (sid, loan_date) not in library_records:
                library_records.add((sid, loan_date))
                category = random.choice(BOOK_CATEGORIES)
                loan_dt = datetime.strptime(loan_date, "%Y-%m-%d")
                days_borrowed = random.randint(1, 60)
                return_date = (loan_dt + timedelta(days=days_borrowed)
                               ).strftime("%Y-%m-%d")

                fine = 0.0
                if days_borrowed > 21:
                    fine = round((days_borrowed - 21) * 0.20, 2)

                sat = random.choices(
                    list(range(1, 11)),
                    weights=[2, 3, 4, 6, 10, 15, 20, 18, 14, 8],
                    k=1)[0] if random.random() < 0.6 else None

                cursor.execute("""
                    INSERT INTO library_usage (student_id, loan_date,
                    book_category, return_date, fine_gbp,
                    satisfaction_rating)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (sid, loan_date, category, return_date, fine, sat))

    # --- Insert Student Feedback (3000) ---
    FEEDBACK_COMMENTS = [
        "Excellent teaching quality",
        "Could use more practical examples",
        "Very well structured module",
        "Assessment feedback was slow",
        "Great use of real-world case studies",
        "Lectures could be more engaging",
        "Good balance of theory and practice",
        "Would recommend to other students",
        "Facilities need improvement",
        "Online resources were very helpful",
        "More tutorial sessions needed",
        "Enjoyed the group work components",
        None, None, None, None  # Many students leave no comment
    ]

    for i in range(3000):
        sid = random.choice(student_id_list)
        mod_id = random.choice(module_ids)
        teaching = random.choices(
            list(range(1, 11)),
            weights=[2, 3, 4, 6, 10, 14, 20, 18, 14, 9], k=1)[0]
        content = random.choices(
            list(range(1, 11)),
            weights=[2, 3, 5, 7, 11, 15, 19, 17, 13, 8], k=1)[0]
        facilities = random.choices(
            list(range(1, 11)),
            weights=[3, 4, 6, 8, 12, 16, 18, 15, 12, 6], k=1)[0]
        overall = round((teaching + content + facilities) / 3)
        overall = max(1, min(10, overall))
        sub_date = (datetime(2022, 6, 1) +
                    timedelta(days=random.randint(0, 1300))
                    ).strftime("%Y-%m-%d")
        comment = random.choice(FEEDBACK_COMMENTS)

        cursor.execute("""
            INSERT INTO student_feedback (student_id, module_id,
            teaching_rating, content_rating, facilities_rating,
            overall_satisfaction, submission_date, comments)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (sid, mod_id, teaching, content, facilities,
              overall, sub_date, comment))

    # --- Indexes ---
    cursor.execute(
        "CREATE INDEX idx_students_course ON students(course_id);")
    cursor.execute(
        "CREATE INDEX idx_modules_course ON modules(course_id);")
    cursor.execute(
        "CREATE INDEX idx_assess_module ON assessments(module_id);")
    cursor.execute(
        "CREATE INDEX idx_assess_student ON assessments(student_id);")
    cursor.execute(
        "CREATE INDEX idx_feedback_student ON student_feedback(student_id);")
    cursor.execute(
        "CREATE INDEX idx_feedback_module ON student_feedback(module_id);")

    conn.commit()

    print("\n" + "=" * 55)
    print("DATABASE GENERATION COMPLETE")
    print("=" * 55)
    tables = ["courses", "students", "modules", "assessments",
              "library_usage", "student_feedback"]
    for t in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {t}")
        print(f"  {t:25s}: {cursor.fetchone()[0]:>6,} rows")
    print(f"\nSaved to: {db_path}")

    conn.close()
    return db_path


if __name__ == "__main__":
    create_database("university_records.db")