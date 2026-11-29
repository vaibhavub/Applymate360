
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "applymate.db"


def get_connection():
    DATA_DIR.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def get_demo_opportunities():
    return [
        (
            "Python Development Intern", "DemoTech Labs",
            "Internship",
            "Work on Python applications, APIs and software development projects.",
            "Computer Science Engineering (CSE);Information Science Engineering (ISE);Artificial Intelligence and Machine Learning (AIML)",
            "2nd Year;3rd Year;4th Year",
            "Python;SQL;Problem Solving",
            "2026-12-15", "₹8,000/month",
            "https://example.com/python-internship"
        ),
        (
            "Embedded Systems Intern", "CircuitWorks Demo",
            "Internship",
            "Explore microcontrollers, embedded programming and hardware-software integration.",
            "Electronics and Communication Engineering (ECE);Electrical and Electronics Engineering (EEE)",
            "2nd Year;3rd Year;4th Year",
            "C;Embedded C;Microcontrollers",
            "2026-12-20", "₹6,000/month",
            "https://example.com/embedded-internship"
        ),
        (
            "Mechanical CAD Intern", "DesignForge Demo",
            "Internship",
            "Assist with 3D modelling, CAD design and mechanical product development.",
            "Mechanical Engineering",
            "2nd Year;3rd Year;4th Year",
            "AutoCAD;SolidWorks;Engineering Drawing",
            "2026-12-18", "₹5,000/month",
            "https://example.com/cad-internship"
        ),
        (
            "Graduate Software Trainee", "NextGen Software Demo",
            "Job",
            "Entry-level software development and testing opportunity.",
            "Computer Science Engineering (CSE);Information Science Engineering (ISE);Artificial Intelligence and Machine Learning (AIML)",
            "4th Year",
            "Python;Java;SQL;Data Structures",
            "2027-01-15", "₹3.5 LPA",
            "https://example.com/software-job"
        ),
        (
            "Engineering Innovation Challenge", "OpenBuild Community",
            "Hackathon",
            "Build an innovative technology prototype.",
            "ALL",
            "1st Year;2nd Year;3rd Year;4th Year",
            "Innovation;Problem Solving;Programming",
            "2026-12-25", "Prize pool: ₹50,000",
            "https://example.com/innovation-hackathon"
        ),
        (
            "AI and Data Science Hackathon", "FutureTech Demo",
            "Hackathon",
            "Create AI-powered applications using data science and machine learning.",
            "Computer Science Engineering (CSE);Information Science Engineering (ISE);Artificial Intelligence and Machine Learning (AIML)",
            "2nd Year;3rd Year;4th Year",
            "Python;Machine Learning;Data Analysis",
            "2027-01-10", "Prize pool: ₹30,000",
            "https://example.com/ai-hackathon"
        ),
        (
            "Engineering Student Excellence Scholarship",
            "Student Futures Foundation", "Scholarship",
            "Demonstration scholarship programme for engineering students.",
            "ALL",
            "1st Year;2nd Year;3rd Year;4th Year",
            "Academic Performance;Communication",
            "2027-01-20", "₹20,000",
            "https://example.com/scholarship"
        ),
        (
            "Renewable Energy Research Programme",
            "GreenEnergy Research Demo", "Research",
            "Explore solar energy, renewable technologies and sustainable engineering.",
            "Electrical and Electronics Engineering (EEE);Mechanical Engineering;Civil Engineering",
            "3rd Year;4th Year",
            "Research;Renewable Energy;Technical Analysis",
            "2027-01-05", "Stipend not specified",
            "https://example.com/energy-research"
        ),
        (
            "VLSI Research Internship", "ChipDesign Research Demo",
            "Research",
            "Introduction to digital design, Verilog modelling and functional verification.",
            "Electronics and Communication Engineering (ECE);Electrical and Electronics Engineering (EEE)",
            "3rd Year;4th Year",
            "Digital Electronics;Verilog;Logic Design",
            "2027-01-12", "₹7,000/month",
            "https://example.com/vlsi-research"
        ),
        (
            "Python Programming Certification", "LearnTech Academy Demo",
            "Certification",
            "Learn Python fundamentals and practical problem solving.",
            "ALL",
            "1st Year;2nd Year;3rd Year;4th Year",
            "Python;Programming",
            "2027-02-01", "Free demonstration programme",
            "https://example.com/python-course"
        ),
        (
            "Structural Design Training Programme",
            "BuildSmart Academy Demo", "Certification",
            "Learn structural analysis and introductory structural software.",
            "Civil Engineering",
            "2nd Year;3rd Year;4th Year",
            "Structural Analysis;AutoCAD",
            "2027-01-25", "Fee not specified",
            "https://example.com/structural-course"
        ),
        (
            "AI for Engineers Graduate Trainee", "IntelliWorks Demo",
            "Job",
            "Explore entry-level AI application development and machine learning.",
            "Artificial Intelligence and Machine Learning (AIML);Computer Science Engineering (CSE);Information Science Engineering (ISE)",
            "4th Year",
            "Python;Machine Learning;SQL",
            "2027-02-10", "₹4 LPA",
            "https://example.com/ai-job"
        )
    ]


def initialize_database():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            branch TEXT NOT NULL,
            academic_year TEXT NOT NULL,
            college TEXT NOT NULL,
            skills TEXT,
            interests TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS opportunities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            organization TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            eligible_branches TEXT NOT NULL,
            eligible_years TEXT NOT NULL,
            required_skills TEXT,
            deadline TEXT,
            stipend TEXT,
            application_url TEXT,
            is_demo INTEGER DEFAULT 1
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS saved_opportunities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_email TEXT NOT NULL,
            opportunity_id INTEGER NOT NULL,
            saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(student_email, opportunity_id),
            FOREIGN KEY(student_email) REFERENCES students(email),
            FOREIGN KEY(opportunity_id) REFERENCES opportunities(id)
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM opportunities"
    ).fetchone()[0]

    if count == 0:
        conn.executemany("""
            INSERT INTO opportunities (
                title, organization, category, description,
                eligible_branches, eligible_years,
                required_skills, deadline, stipend,
                application_url, is_demo
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
        """, get_demo_opportunities())

    conn.commit()
    conn.close()


def save_student(name, email, branch, academic_year,
                 college, skills, interests):

    conn = get_connection()

    conn.execute("""
        INSERT INTO students
        (name, email, branch, academic_year,
         college, skills, interests)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(email) DO UPDATE SET
            name = excluded.name,
            branch = excluded.branch,
            academic_year = excluded.academic_year,
            college = excluded.college,
            skills = excluded.skills,
            interests = excluded.interests
    """, (
        name, email, branch, academic_year,
        college, skills, interests
    ))

    conn.commit()
    conn.close()


def get_student(email):
    conn = get_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE email = ?",
        (email,)
    ).fetchone()

    conn.close()

    return dict(student) if student else None


def get_all_opportunities():
    conn = get_connection()

    opportunities = conn.execute("""
        SELECT * FROM opportunities
        ORDER BY deadline ASC
    """).fetchall()

    conn.close()

    return [dict(row) for row in opportunities]


def save_opportunity(email, opportunity_id):
    conn = get_connection()

    conn.execute("""
        INSERT OR IGNORE INTO saved_opportunities
        (student_email, opportunity_id)
        VALUES (?, ?)
    """, (email, opportunity_id))

    conn.commit()
    conn.close()


def get_saved_opportunities(email):
    conn = get_connection()

    saved = conn.execute("""
        SELECT o.*
        FROM opportunities o
        JOIN saved_opportunities s
        ON o.id = s.opportunity_id
        WHERE s.student_email = ?
        ORDER BY s.saved_at DESC
    """, (email,)).fetchall()

    conn.close()

    return [dict(row) for row in saved]


def remove_saved_opportunity(email, opportunity_id):
    conn = get_connection()

    conn.execute("""
        DELETE FROM saved_opportunities
        WHERE student_email = ? AND opportunity_id = ?
    """, (email, opportunity_id))

    conn.commit()
    conn.close()


def get_saved_ids(email):
    conn = get_connection()

    rows = conn.execute("""
        SELECT opportunity_id
        FROM saved_opportunities
        WHERE student_email = ?
    """, (email,)).fetchall()

    conn.close()

    return {row["opportunity_id"] for row in rows}
