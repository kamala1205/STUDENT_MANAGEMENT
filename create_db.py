import sqlite3
def create_db():
    con = sqlite3.connect(database='rms.db')
    cursor = con.cursor()
    # Create course table
    cursor.execute('''CREATE TABLE IF NOT EXISTS course(
        cid INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        duration TEXT NOT NULL,
        charges TEXT NOT NULL,
        description TEXT NOT NULL)''')
    con.commit()
    cursor.execute('''CREATE TABLE IF NOT EXISTS student(
        roll INTEGER PRIMARY KEY AUTOINCREMENT,
        name text,
        email text,
        gender text,
        dob text,
        contact text,
        addmission text,
        course text,
        state text,
        city text,
        pin text,
        address)''')
    con.commit()
    
    con.close()




    
create_db()    