import sqlite3
import random
from datetime import datetime, timedelta

def create_connection(db_file):
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(e)
    return None

def create_tables(conn):
    cursor = conn.cursor()
    
    # 1. Departments Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS departments (
        department_id INTEGER PRIMARY KEY,
        department_name TEXT NOT NULL,
        manager_id INTEGER,
        location TEXT,
        budget_code TEXT
    );
    """)

    # 2. Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT UNIQUE,
        phone_number TEXT,
        hire_date TEXT,
        job_title TEXT,
        department_id INTEGER,
        is_active BOOLEAN DEFAULT 1,
        FOREIGN KEY (department_id) REFERENCES departments (department_id)
    );
    """)

    # 3. Salaries Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS salaries (
        salary_id INTEGER PRIMARY KEY,
        user_id INTEGER,
        amount REAL,
        currency TEXT DEFAULT 'USD',
        effective_start_date TEXT,
        effective_end_date TEXT,
        FOREIGN KEY (user_id) REFERENCES users (user_id)
    );
    """)
    conn.commit()

def populate_data(conn):
    cursor = conn.cursor()
    
    # --- Insert Departments ---
    depts = [
        (1, 'Engineering', 101, 'New York', 'ENG-2024'),
        (2, 'Sales', 102, 'San Francisco', 'SAL-2024'),
        (3, 'HR', 103, 'Chicago', 'HR-2024'),
        (4, 'Marketing', 104, 'New York', 'MKT-2024')
    ]
    cursor.executemany("INSERT OR IGNORE INTO departments VALUES (?, ?, ?, ?, ?)", depts)

    # --- Insert Users ---
    # (We'll generate 20 random users)
    first_names = ['Alice', 'Bob', 'Charlie', 'Diana', 'Evan', 'Fiona', 'George', 'Hannah', 'Ian', 'Julia']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']
    titles = ['Software Engineer', 'Senior Engineer', 'Sales Rep', 'HR Specialist', 'Marketing Lead', 'Manager']
    
    users_data = []
    salaries_data = []
    
    for i in range(1, 21):
        f_name = random.choice(first_names)
        l_name = random.choice(last_names)
        email = f"{f_name.lower()}.{l_name.lower()}{i}@company.com"
        phone = f"555-01{i:02d}"
        dept_id = random.choice([1, 2, 3, 4])
        title = random.choice(titles)
        # Random hire date in last 5 years
        start_date = datetime.now() - timedelta(days=random.randint(100, 1800))
        hire_date_str = start_date.strftime("%Y-%m-%d")
        
        users_data.append((
            100 + i, f_name, l_name, email, phone, hire_date_str, title, dept_id, 1
        ))

        # --- Insert Current Salary ---
        base_salary = random.randint(50000, 150000)
        salaries_data.append((
            None, 100 + i, base_salary, 'USD', hire_date_str, None 
        ))

    cursor.executemany("INSERT OR IGNORE INTO users VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", users_data)
    cursor.executemany("INSERT INTO salaries VALUES (?, ?, ?, ?, ?, ?)", salaries_data)
    
    conn.commit()
    print(f"Database populated with {len(users_data)} users and {len(depts)} departments.")

def main():
    database = "company.db"
    
    conn = create_connection(database)
    if conn is not None:
        create_tables(conn)
        populate_data(conn)
        conn.close()
    else:
        print("Error! cannot create the database connection.")

if __name__ == '__main__':
    main()