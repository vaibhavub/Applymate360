
import sqlite3
from pathlib import Path
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "applymate.db"


# =====================================================
# CAREER ROADMAP DATABASE
# =====================================================

ROADMAPS = {

    "Computer Science Engineering (CSE)": {
        "Software Development": [
            ("Programming Fundamentals", "Python, Java, variables, loops and functions",
             "Build a calculator application", "Python Documentation", "https://docs.python.org/3/"),
            ("Data Structures and Algorithms", "Arrays, linked lists, stacks, queues, trees and sorting",
             "Build a student record management system", "GeeksforGeeks", "https://www.geeksforgeeks.org/"),
            ("Web Development", "HTML, CSS, JavaScript and frontend fundamentals",
             "Build a personal portfolio website", "MDN Web Docs", "https://developer.mozilla.org/"),
            ("Backend Development", "APIs, databases, authentication and SQL",
             "Build a REST API for a task manager", "FastAPI Documentation", "https://fastapi.tiangolo.com/"),
            ("Deployment and Git", "Git, GitHub, testing and deployment",
             "Deploy a complete full-stack application", "GitHub Skills", "https://skills.github.com/")
        ],
        "Cybersecurity": [
            ("Computer Fundamentals", "Operating systems, networking and computer architecture",
             "Create a network topology diagram", "Cisco Networking Academy", "https://www.netacad.com/"),
            ("Linux and Networking", "Linux commands, TCP/IP, DNS and ports",
             "Build a Linux networking lab", "Linux Documentation", "https://docs.kernel.org/"),
            ("Security Fundamentals", "Cryptography, authentication and access control",
             "Create a password strength analyser", "OWASP", "https://owasp.org/"),
            ("Security Testing", "Web vulnerabilities, security testing and ethical hacking concepts",
             "Create a controlled web security testing lab", "OWASP Web Security Testing Guide", "https://owasp.org/www-project-web-security-testing-guide/"),
            ("Security Projects", "Incident response, secure coding and reporting",
             "Prepare a sample vulnerability assessment report", "PortSwigger Academy", "https://portswigger.net/web-security")
        ],
        "Cloud Computing": [
            ("Programming and Linux", "Python, command line and Linux fundamentals",
             "Build a Linux system monitoring script", "Python Documentation", "https://docs.python.org/3/"),
            ("Networking Fundamentals", "IP addresses, DNS, HTTP and networking",
             "Create a network architecture diagram", "Cisco Networking Academy", "https://www.netacad.com/"),
            ("Cloud Fundamentals", "Virtual machines, storage and cloud services",
             "Deploy a basic cloud-hosted application", "AWS Skill Builder", "https://skillbuilder.aws/"),
            ("Containers and DevOps", "Docker, CI/CD and infrastructure fundamentals",
             "Containerise a Python application", "Docker Docs", "https://docs.docker.com/"),
            ("Cloud Project", "Deployment, monitoring and security",
             "Deploy and monitor a web application", "Microsoft Learn", "https://learn.microsoft.com/")
        ]
    },

    "Information Science Engineering (ISE)": {
        "Software Engineering": [
            ("Programming Fundamentals", "Python, Java and programming logic",
             "Build a student management system", "Python Documentation", "https://docs.python.org/3/"),
            ("Data Structures", "Arrays, trees, stacks, queues and algorithms",
             "Build a search and sorting visualiser", "GeeksforGeeks", "https://www.geeksforgeeks.org/"),
            ("Database Management", "SQL, relational databases and normalisation",
             "Design a college database", "PostgreSQL", "https://www.postgresql.org/docs/"),
            ("Application Development", "Frontend, backend and API development",
             "Build a complete web application", "MDN Web Docs", "https://developer.mozilla.org/"),
            ("Software Engineering", "Git, testing and deployment",
             "Publish a collaborative software project", "GitHub Skills", "https://skills.github.com/")
        ],
        "Data Analytics": [
            ("Statistics Fundamentals", "Probability, statistics and data interpretation",
             "Analyse a sample student performance dataset", "Khan Academy", "https://www.khanacademy.org/"),
            ("Python for Data", "Python, NumPy and Pandas",
             "Create a data cleaning project", "Pandas Documentation", "https://pandas.pydata.org/docs/"),
            ("Data Visualisation", "Charts, Matplotlib and dashboard design",
             "Build an interactive analytics dashboard", "Matplotlib", "https://matplotlib.org/"),
            ("SQL and Data Analysis", "Queries, joins and aggregations",
             "Build a sales analysis project", "SQLBolt", "https://sqlbolt.com/"),
            ("Portfolio", "Reporting and analytical communication",
             "Publish an end-to-end data analytics project", "Kaggle", "https://www.kaggle.com/learn")
        ],
        "Cloud Computing": [
            ("Programming and Linux", "Python and Linux fundamentals",
             "Build a system monitoring script", "Python Documentation", "https://docs.python.org/3/"),
            ("Networking", "TCP/IP, DNS and HTTP",
             "Map a sample network", "Cisco Networking Academy", "https://www.netacad.com/"),
            ("Cloud Fundamentals", "Compute, storage and databases",
             "Deploy a simple cloud application", "AWS Skill Builder", "https://skillbuilder.aws/"),
            ("Containers", "Docker and deployment",
             "Containerise a web application", "Docker Docs", "https://docs.docker.com/"),
            ("Cloud Project", "Monitoring and security",
             "Deploy a monitored application", "Microsoft Learn", "https://learn.microsoft.com/")
        ]
    },

    "Electronics and Communication Engineering (ECE)": {
        "VLSI Design and Verification": [
            ("Digital Electronics", "Boolean algebra, logic gates, combinational and sequential circuits",
             "Design a 4-bit ALU", "Neso Academy", "https://www.nesoacademy.org/"),
            ("Verilog HDL", "Modules, RTL coding, testbenches and simulation",
             "Design a counter and FIFO", "HDLBits", "https://hdlbits.01xz.net/wiki/Main_Page"),
            ("SystemVerilog", "Data types, arrays, interfaces, tasks and functions",
             "Build a SystemVerilog testbench", "EDA Playground", "https://www.edaplayground.com/"),
            ("Functional Verification", "Assertions, constrained random testing and functional coverage",
             "Verify an APB peripheral", "Accellera", "https://www.accellera.org/"),
            ("UVM and Internship Preparation", "UVM components, sequences, drivers and monitors",
             "Develop a reusable verification environment", "Verification Academy", "https://verificationacademy.com/")
        ],
        "Embedded Systems": [
            ("C Programming", "Variables, pointers, functions and memory",
             "Build a menu-driven embedded application", "Learn-C.org", "https://www.learn-c.org/"),
            ("Microcontrollers", "GPIO, timers, interrupts and peripheral interfaces",
             "Build an LED and button controller", "Arduino Documentation", "https://docs.arduino.cc/"),
            ("Communication Protocols", "UART, SPI and I2C",
             "Interface a sensor using I2C", "Arduino Documentation", "https://docs.arduino.cc/"),
            ("Embedded Programming", "Drivers, ADC, PWM and real-time concepts",
             "Build a sensor monitoring system", "ESP-IDF Documentation", "https://docs.espressif.com/projects/esp-idf/en/stable/"),
            ("Embedded Project", "Hardware-software integration and debugging",
             "Build a complete IoT prototype", "ESP-IDF Documentation", "https://docs.espressif.com/projects/esp-idf/en/stable/")
        ],
        "Telecommunications": [
            ("Signal Fundamentals", "Signals, systems and Fourier transforms",
             "Generate and analyse basic signals", "NPTEL", "https://nptel.ac.in/"),
            ("Communication Systems", "AM, FM, modulation and demodulation",
             "Simulate an AM communication system", "MATLAB", "https://www.mathworks.com/help/"),
            ("Digital Communications", "Sampling, quantisation and digital modulation",
             "Simulate a digital modulation system", "GNU Radio", "https://www.gnuradio.org/"),
            ("Wireless Networks", "Wireless communication and network architecture",
             "Compare wireless communication techniques", "NPTEL", "https://nptel.ac.in/"),
            ("Specialisation Project", "Communication system design and performance analysis",
             "Develop a wireless communication simulation", "GNU Radio", "https://www.gnuradio.org/")
        ]
    },

    "Electrical and Electronics Engineering (EEE)": {
        "Power Systems": [
            ("Electrical Fundamentals", "Circuit theory, AC and DC fundamentals",
             "Analyse a basic electrical circuit", "NPTEL", "https://nptel.ac.in/"),
            ("Electrical Machines", "Transformers, motors and generators",
             "Prepare an electrical machine analysis", "NPTEL", "https://nptel.ac.in/"),
            ("Power System Analysis", "Generation, transmission and distribution",
             "Model a simple power distribution system", "MATLAB", "https://www.mathworks.com/help/"),
            ("Protection Systems", "Relays, circuit breakers and fault analysis",
             "Simulate an electrical fault scenario", "NPTEL", "https://nptel.ac.in/"),
            ("Power Project", "Load flow and system analysis",
             "Develop a power system simulation", "MATLAB", "https://www.mathworks.com/help/")
        ],
        "Electrical Design": [
            ("Circuit Design", "Electrical circuits and component fundamentals",
             "Design a regulated power supply", "All About Circuits", "https://www.allaboutcircuits.com/"),
            ("Electrical Drawings", "Single-line diagrams and electrical layouts",
             "Create a residential electrical layout", "Autodesk", "https://www.autodesk.com/"),
            ("Machines and Drives", "Motors, drives and control",
             "Analyse motor speed control", "NPTEL", "https://nptel.ac.in/"),
            ("Control Systems", "Feedback, stability and controllers",
             "Simulate a feedback control system", "MATLAB", "https://www.mathworks.com/help/"),
            ("Design Project", "Electrical system design and documentation",
             "Prepare a complete electrical design proposal", "Autodesk", "https://www.autodesk.com/")
        ],
        "Renewable Energy": [
            ("Energy Fundamentals", "Energy conversion and electrical fundamentals",
             "Compare conventional and renewable energy", "NPTEL", "https://nptel.ac.in/"),
            ("Solar Energy", "Solar cells, panels and photovoltaic systems",
             "Estimate a rooftop solar installation", "NREL", "https://www.nrel.gov/"),
            ("Power Electronics", "Converters, inverters and controllers",
             "Simulate a DC-DC converter", "MATLAB", "https://www.mathworks.com/help/"),
            ("Energy Storage", "Batteries and energy management",
             "Develop a battery monitoring concept", "NREL", "https://www.nrel.gov/"),
            ("Renewable Project", "Solar system design and analysis",
             "Design a small solar power system", "NREL", "https://www.nrel.gov/")
        ]
    },

    "Mechanical Engineering": {
        "CAD Design": [
            ("Engineering Drawing", "Orthographic views, dimensions and projections",
             "Create a component drawing", "NPTEL", "https://nptel.ac.in/"),
            ("2D CAD", "Technical drawings and dimensioning",
             "Design a mechanical assembly drawing", "Autodesk", "https://www.autodesk.com/"),
            ("3D Modelling", "Part modelling and assemblies",
             "Create a 3D mechanical assembly", "Onshape Learning Center", "https://learn.onshape.com/"),
            ("Engineering Analysis", "Material selection and basic stress analysis",
             "Analyse a mechanical component", "Ansys Learning", "https://www.ansys.com/academic"),
            ("CAD Portfolio", "Design documentation and technical presentation",
             "Create a complete mechanical design portfolio", "Autodesk", "https://www.autodesk.com/")
        ],
        "Robotics": [
            ("Mechanical Fundamentals", "Mechanisms, motion and basic machine design",
             "Design a simple mechanical linkage", "NPTEL", "https://nptel.ac.in/"),
            ("Electronics and Programming", "Sensors, actuators and Python/C basics",
             "Control a servo motor", "Arduino Documentation", "https://docs.arduino.cc/"),
            ("Robotics Fundamentals", "Kinematics and robot configurations",
             "Simulate a robotic arm", "ROS", "https://docs.ros.org/"),
            ("Robot Control", "Motion planning and feedback control",
             "Build a line-following robot simulation", "ROS", "https://docs.ros.org/"),
            ("Robotics Project", "System integration and testing",
             "Develop a robotic prototype", "ROS", "https://docs.ros.org/")
        ],
        "Automotive Engineering": [
            ("Automotive Fundamentals", "Vehicle components and basic vehicle dynamics",
             "Prepare a vehicle systems report", "NPTEL", "https://nptel.ac.in/"),
            ("CAD and Design", "Automotive components and 3D modelling",
             "Design a mechanical vehicle component", "Onshape Learning Center", "https://learn.onshape.com/"),
            ("Vehicle Dynamics", "Suspension, braking and steering systems",
             "Analyse a suspension system", "NPTEL", "https://nptel.ac.in/"),
            ("Powertrain", "IC engines, electric motors and transmission",
             "Compare electric and conventional powertrains", "NPTEL", "https://nptel.ac.in/"),
            ("Automotive Project", "Design, testing and technical documentation",
             "Prepare a vehicle design project", "SAE International", "https://www.sae.org/")
        ]
    },

    "Civil Engineering": {
        "Structural Engineering": [
            ("Engineering Mechanics", "Forces, equilibrium and structural fundamentals",
             "Analyse a simply supported beam", "NPTEL", "https://nptel.ac.in/"),
            ("Structural Analysis", "Beams, trusses and frames",
             "Solve a truss analysis problem", "NPTEL", "https://nptel.ac.in/"),
            ("Concrete and Steel", "Material properties and structural design concepts",
             "Prepare a basic RCC design exercise", "NPTEL", "https://nptel.ac.in/"),
            ("Structural Software", "Structural modelling and analysis tools",
             "Create a structural model", "Autodesk", "https://www.autodesk.com/"),
            ("Structural Project", "Design calculations and technical reporting",
             "Prepare a small building structural proposal", "NPTEL", "https://nptel.ac.in/")
        ],
        "Construction Management": [
            ("Construction Fundamentals", "Construction materials and methods",
             "Prepare a construction method statement", "NPTEL", "https://nptel.ac.in/"),
            ("Estimation", "Quantity surveying and cost estimation",
             "Prepare a building quantity estimate", "NPTEL", "https://nptel.ac.in/"),
            ("Project Planning", "Scheduling, resources and project planning",
             "Create a construction project schedule", "Microsoft Learn", "https://learn.microsoft.com/"),
            ("Site Management", "Quality, safety and site documentation",
             "Prepare a site inspection checklist", "OSHA", "https://www.osha.gov/"),
            ("Management Project", "Cost, schedule and project reporting",
             "Create a construction management plan", "NPTEL", "https://nptel.ac.in/")
        ]
    },

    "Artificial Intelligence and Machine Learning (AIML)": {
        "Machine Learning": [
            ("Python Programming", "Python, functions and data structures",
             "Build a data processing script", "Python Documentation", "https://docs.python.org/3/"),
            ("Mathematics and Statistics", "Linear algebra, probability and statistics",
             "Analyse a sample dataset", "Khan Academy", "https://www.khanacademy.org/"),
            ("Data Processing", "NumPy, Pandas and visualisation",
             "Create an exploratory data analysis report", "Pandas", "https://pandas.pydata.org/docs/"),
            ("Machine Learning", "Regression, classification and model evaluation",
             "Build a prediction model", "Scikit-learn", "https://scikit-learn.org/stable/"),
            ("ML Project", "Model deployment and evaluation",
             "Deploy an end-to-end machine learning application", "Kaggle", "https://www.kaggle.com/learn")
        ],
        "Data Science": [
            ("Python and SQL", "Programming and database fundamentals",
             "Analyse a sample database", "Python Documentation", "https://docs.python.org/3/"),
            ("Statistics", "Probability, distributions and hypothesis testing",
             "Perform statistical analysis on a dataset", "Khan Academy", "https://www.khanacademy.org/"),
            ("Data Analysis", "Pandas, NumPy and data cleaning",
             "Clean and analyse a real-world dataset", "Pandas", "https://pandas.pydata.org/docs/"),
            ("Visualisation", "Charts, dashboards and storytelling",
             "Build a data analytics dashboard", "Matplotlib", "https://matplotlib.org/"),
            ("Data Science Project", "End-to-end analysis and communication",
             "Publish a complete data science project", "Kaggle", "https://www.kaggle.com/learn")
        ]
    },

    "Biotechnology": {
        "Bioinformatics": [
            ("Biology Fundamentals", "Cell biology, genetics and molecular biology",
             "Prepare a gene structure report", "NCBI", "https://www.ncbi.nlm.nih.gov/"),
            ("Programming", "Python and biological data handling",
             "Write a biological sequence analysis script", "Biopython", "https://biopython.org/"),
            ("Sequence Analysis", "DNA and protein sequence analysis",
             "Analyse a sample DNA sequence", "NCBI BLAST", "https://blast.ncbi.nlm.nih.gov/"),
            ("Computational Biology", "Databases and bioinformatics tools",
             "Compare biological sequences", "EMBL-EBI", "https://www.ebi.ac.uk/"),
            ("Bioinformatics Project", "Data analysis and scientific reporting",
             "Prepare a bioinformatics research report", "NCBI", "https://www.ncbi.nlm.nih.gov/")
        ],
        "Bioprocess Engineering": [
            ("Biotechnology Fundamentals", "Microbiology and biochemistry",
             "Prepare a fermentation process diagram", "NPTEL", "https://nptel.ac.in/"),
            ("Bioreactors", "Reactor types and process parameters",
             "Compare bioreactor configurations", "NPTEL", "https://nptel.ac.in/"),
            ("Process Engineering", "Mass balance and heat transfer",
             "Solve a basic process balance problem", "NPTEL", "https://nptel.ac.in/"),
            ("Process Monitoring", "Instrumentation and quality control",
             "Design a process monitoring plan", "NPTEL", "https://nptel.ac.in/"),
            ("Bioprocess Project", "Process optimisation and reporting",
             "Develop a bioprocess case study", "NPTEL", "https://nptel.ac.in/")
        ]
    },

    "Other": {
        "Programming Foundations": [
            ("Computer Fundamentals", "Understand computers, operating systems and programming concepts",
             "Prepare a computer fundamentals guide", "Microsoft Learn", "https://learn.microsoft.com/"),
            ("Programming", "Learn Python fundamentals and problem solving",
             "Build a calculator application", "Python Documentation", "https://docs.python.org/3/"),
            ("Data Handling", "Understand databases and data management",
             "Build a simple record management system", "SQLite", "https://www.sqlite.org/docs.html"),
            ("Project Development", "Learn application development and Git",
             "Build and publish a small application", "GitHub Skills", "https://skills.github.com/"),
            ("Career Preparation", "Resume, portfolio and interview preparation",
             "Create a technical project portfolio", "GitHub", "https://github.com/")
        ],
        "Engineering Research": [
            ("Research Fundamentals", "Scientific methods and problem identification",
             "Identify an engineering problem", "NPTEL", "https://nptel.ac.in/"),
            ("Literature Review", "Technical papers and research methodology",
             "Prepare a literature review", "Google Scholar", "https://scholar.google.com/"),
            ("Data Collection", "Research data and analysis",
             "Collect and analyse sample data", "Kaggle", "https://www.kaggle.com/"),
            ("Technical Documentation", "Reports and presentation skills",
             "Prepare a technical research report", "Overleaf", "https://www.overleaf.com/"),
            ("Research Project", "Prototyping, analysis and conclusions",
             "Present an engineering research proposal", "NPTEL", "https://nptel.ac.in/")
        ]
    }
}


# =====================================================
# PROGRESS STORAGE
# =====================================================

def initialize_roadmap_database():

    DB_PATH.parent.mkdir(exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS roadmap_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_email TEXT NOT NULL,
            career TEXT NOT NULL,
            stage_index INTEGER NOT NULL,
            completed INTEGER DEFAULT 0,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(student_email, career, stage_index)
        )
    """)

    conn.commit()
    conn.close()


def get_progress(email, career):

    conn = sqlite3.connect(DB_PATH)

    rows = conn.execute("""
        SELECT stage_index
        FROM roadmap_progress
        WHERE student_email = ?
        AND career = ?
        AND completed = 1
    """, (email, career)).fetchall()

    conn.close()

    return {row[0] for row in rows}


def update_progress(email, career, stage_index, completed):

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        INSERT INTO roadmap_progress
        (student_email, career, stage_index, completed)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(student_email, career, stage_index)
        DO UPDATE SET
            completed = excluded.completed,
            updated_at = CURRENT_TIMESTAMP
    """, (
        email,
        career,
        stage_index,
        int(completed)
    ))

    conn.commit()
    conn.close()


# =====================================================
# CAREER ROADMAP PAGE
# =====================================================

def render_roadmap_page():

    initialize_roadmap_database()

    st.title("📚 Career Roadmaps")

    st.write(
        "Follow structured learning paths, build projects "
        "and track your career development."
    )

    email = st.text_input(
        "Enter your registered email",
        key="roadmap_email"
    )

    if not email.strip():
        st.info("Enter your registered email to access your roadmap.")
        return

    from database import get_student

    student = get_student(email.strip().lower())

    if not student:
        st.error("Student profile not found. Please register first.")
        return

    branch = student["branch"]

    if branch not in ROADMAPS:
        branch = "Other"

    st.success(
        f"Profile loaded: {student['name']} | "
        f"{student['branch']} | {student['academic_year']}"
    )

    st.subheader("Choose Your Career Path")

    careers = list(ROADMAPS[branch].keys())

    career = st.selectbox(
        "Select your target career",
        careers,
        key="roadmap_career"
    )

    roadmap = ROADMAPS[branch][career]

    completed = get_progress(student["email"], career)

    total = len(roadmap)
    completed_count = len(completed)
    percentage = round(completed_count / total * 100)

    st.divider()

    st.subheader(f"{career} Roadmap")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Learning Stages", total)
    col2.metric("Completed Stages", completed_count)
    col3.metric("Overall Progress", f"{percentage}%")

    st.progress(percentage / 100)

    st.caption(
        f"Your {branch} career development journey"
    )

    st.divider()

    st.subheader("Your Learning Journey")

    for index, stage in enumerate(roadmap):

        title, skills, project, resource, url = stage

        with st.container(border=True):

            st.markdown(f"### Stage {index + 1}: {title}")

            st.write("**Skills to learn:**")
            st.write(skills)

            st.write("**Suggested project:**")
            st.info(project)

            st.write("**Learning resource:**")

            st.link_button(
                f"Explore {resource}",
                url
            )

            widget_key = (
                f"roadmap_{student['email']}_{career}_{index}"
            )

            is_completed = st.checkbox(
                "Mark this stage as completed",
                value=index in completed,
                key=widget_key
            )

            if is_completed != (index in completed):

                update_progress(
                    student["email"],
                    career,
                    index,
                    is_completed
                )

                st.rerun()

    st.divider()

    if percentage == 100:

        st.success(
            "🎉 Congratulations! You have completed this career roadmap."
        )

    else:

        st.info(
            f"You have completed {completed_count} out of {total} learning stages. "
            "Keep progressing towards your career goal!"
        )
