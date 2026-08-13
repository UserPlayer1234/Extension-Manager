# CREATE TABLE REQUESTS

CREATE_EXTENSIONS_TBL = """CREATE TABLE IF NOT EXISTS extensions (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            course_id INTEGER NOT NULL,
                            name TEXT NOT NULL,
                            email TEXT NOT NULL,
                            assignment TEXT NOT NULL,
                            date_submitted TEXT,
                            deadline TEXT NOT NULL,
                            category TEXT NOT NULL,
                            reason TEXT NOT NULL,
                            approved INTEGER,
                            approver TEXT,
                            note TEXT
                            )"""

CREATE_USERS_TBL = """CREATE TABLE IF NOT EXISTS users (
                            id TEXT PRIMARY KEY NOT NULL,
                            email TEXT NOT NULL,
                            name TEXT NOT NULL,
                            access_token TEXT NOT NULL,
                            refresh_token TEXT,
                            expires_at TEXT NOT NULL,
                            created_at TEXT DEFAULT CURRENT_TIMESTAMP
                            )"""

CREATE_COURSES_TBL = """CREATE TABLE IF NOT EXISTS courses (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            user_id TEXT NOT NULL,
                            name TEXT NOT NULL,
                            form_id TEXT NOT NULL,
                            form_url TEXT NOT NULL
                            )"""

CREATE_SESSIONS_TBL = """CREATE TABLE IF NOT EXISTS sessions (
                        session_id TEXT PRIMARY KEY,
                        user_id TEXT NOT NULL,
                        expires_at TEXT NOT NULL,
                        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                        )"""

# INSERT REQUESTS

INSERT_EXTENSION = """INSERT INTO extensions (
                    course_id,
                    name,
                    email,
                    assignment,
                    date_submitted,
                    deadline,
                    category,
                    reason
                    ) VALUES (
                    :course_id,
                    :name,
                    :email,
                    :assignment,
                    :date_submitted,
                    :deadline,
                    :category,
                    :reason
                    )"""

INSERT_USER = """INSERT INTO users (
                id, 
                email, 
                name, 
                access_token, 
                refresh_token, 
                expires_at
                ) VALUES (
                :id, 
                :email, 
                :name, 
                :access_token, 
                :refresh_token, 
                :expires_at
                )"""

INSERT_COURSE = """INSERT INTO courses (
                user_id,
                name,
                form_id,
                form_url
                ) VALUES (
                :user_id,
                :name,
                :form_id,
                :form_url
                )"""

INSERT_SESSION = """INSERT INTO sessions (
                    session_id,
                    user_id,
                    expires_at
                    ) VALUES (
                    :session_id,
                    :user_id,
                    :expires_at
                    )"""

# UPDATE REQUESTS

UPDATE_EXTENSION = """UPDATE extensions SET
                    approved = :approved,
                    approver = :approver,
                    note = :note
                    WHERE
                    id = :id
                    """

# SELECT REQUESTS

SELECT_EXTENSION = """SELECT * FROM extensions WHERE id = :id"""

SELECT_ALL_EXTENSIONS = """SELECT * FROM extensions WHERE course_id = :course_id"""

SELECT_COURSE = """SELECT * FROM courses WHERE id = :id"""

SELECT_ALL_COURSES = """SELECT * FROM courses WHERE user_id = :user_id"""

SELECT_SESSION = """SELECT * FROM sessions WHERE session_id = :session_id"""

# CHECK REQUESTS

EXISTS_SESSION = f"""EXISTS({SELECT_SESSION})"""
CHECK_SESSION = f"""SELECT {EXISTS_SESSION}"""

# CLEAR REQUESTS

CLEAR_SESSIONS = """DELETE FROM sessions"""