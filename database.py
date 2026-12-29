import sqlite3
import json
import os

from werkzeug.security import generate_password_hash, check_password_hash


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_PATH = os.path.join(
    BASE_DIR,
    "loan_analyzer.db"
)


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")

    return conn


# ============================================================
# INITIALIZE DATABASE
# ============================================================

def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    # ========================================================
    # USERS TABLE
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # ========================================================
    # USER INFORMATION TABLE
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_information (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER UNIQUE NOT NULL,

            username TEXT NOT NULL,

            full_name TEXT NOT NULL,

            email TEXT NOT NULL,

            phone TEXT NOT NULL,

            alternate_phone TEXT,

            date_of_birth TEXT,

            gender TEXT,

            address TEXT,

            city TEXT,

            state TEXT,

            pincode TEXT,

            occupation TEXT,

            monthly_salary REAL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (user_id)
                REFERENCES users(id)
                ON DELETE CASCADE
        )
    """)

    # ========================================================
    # LOAN APPLICATIONS TABLE
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS loan_applications (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            username TEXT,

            applicant_id TEXT NOT NULL,

            monthly_income REAL NOT NULL,

            existing_loan_amount REAL NOT NULL,

            existing_emi REAL NOT NULL,

            credit_score INTEGER NOT NULL,

            employment_experience REAL NOT NULL,

            requested_loan_amount REAL NOT NULL,

            requested_tenure INTEGER NOT NULL,

            other_monthly_commitments REAL NOT NULL,

            risk_score REAL,

            classification TEXT,

            recommendation TEXT,

            decision_reason TEXT,

            affordability_status TEXT,

            affordability_message TEXT,

            financial_analysis TEXT,

            risk_components TEXT,

            reasons TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (user_id)
                REFERENCES users(id)
                ON DELETE CASCADE
        )
    """)

    conn.commit()

    # ========================================================
    # LOAN TABLE MIGRATION
    # ========================================================

    cursor.execute("""
        PRAGMA table_info(loan_applications)
    """)

    existing_columns = [
        row["name"]
        for row in cursor.fetchall()
    ]

    required_columns = {

        "user_id": "INTEGER",
        "username": "TEXT",
        "applicant_id": "TEXT",
        "monthly_income": "REAL",
        "existing_loan_amount": "REAL",
        "existing_emi": "REAL",
        "credit_score": "INTEGER",
        "employment_experience": "REAL",
        "requested_loan_amount": "REAL",
        "requested_tenure": "INTEGER",
        "other_monthly_commitments": "REAL",
        "risk_score": "REAL",
        "classification": "TEXT",
        "recommendation": "TEXT",
        "decision_reason": "TEXT",
        "affordability_status": "TEXT",
        "affordability_message": "TEXT",
        "financial_analysis": "TEXT",
        "risk_components": "TEXT",
        "reasons": "TEXT",
        "created_at": "TIMESTAMP"
    }

    for column, data_type in required_columns.items():

        if column not in existing_columns:

            try:

                cursor.execute(
                    f"""
                    ALTER TABLE loan_applications
                    ADD COLUMN {column} {data_type}
                    """
                )

            except sqlite3.OperationalError as e:

                print(
                    f"Migration warning for {column}: {e}"
                )

    conn.commit()

    # ========================================================
    # INFORMATION TABLE MIGRATION
    # ========================================================

    cursor.execute("""
        PRAGMA table_info(user_information)
    """)

    info_columns = [
        row["name"]
        for row in cursor.fetchall()
    ]

    required_info_columns = {

        "user_id": "INTEGER",
        "username": "TEXT",
        "full_name": "TEXT",
        "email": "TEXT",
        "phone": "TEXT",
        "alternate_phone": "TEXT",
        "date_of_birth": "TEXT",
        "gender": "TEXT",
        "address": "TEXT",
        "city": "TEXT",
        "state": "TEXT",
        "pincode": "TEXT",
        "occupation": "TEXT",
        "monthly_salary": "REAL",
        "created_at": "TIMESTAMP",
        "updated_at": "TIMESTAMP"
    }

    for column, data_type in required_info_columns.items():

        if column not in info_columns:

            try:

                cursor.execute(
                    f"""
                    ALTER TABLE user_information
                    ADD COLUMN {column} {data_type}
                    """
                )

            except sqlite3.OperationalError as e:

                print(
                    f"Information migration warning for {column}: {e}"
                )

    conn.commit()

    conn.close()

    print("✅ Database initialized successfully.")


# ============================================================
# REGISTER USER
# ============================================================

def register_user(username, password):

    username = username.strip()

    if not username or not password:
        return False

    conn = get_connection()

    try:

        hashed_password = generate_password_hash(password)

        conn.execute("""
            INSERT INTO users (
                username,
                password
            )
            VALUES (?, ?)
        """, (
            username,
            hashed_password
        ))

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    except Exception as e:

        print("❌ Registration error:", e)

        return False

    finally:

        conn.close()


# ============================================================
# AUTHENTICATE USER
# ============================================================

def authenticate_user(username, password):

    username = username.strip()

    conn = get_connection()

    try:

        user = conn.execute("""
            SELECT *
            FROM users
            WHERE username = ?
        """, (
            username,
        )).fetchone()

    finally:

        conn.close()

    if user is None:
        return None

    try:

        if check_password_hash(
            user["password"],
            password
        ):

            return dict(user)

    except Exception as e:

        print("❌ Authentication error:", e)

    return None


# ============================================================
# VERIFY USER
# ============================================================

def verify_user(username, password):

    return authenticate_user(
        username,
        password
    )


# ============================================================
# GET USER ID
# ============================================================

def get_user_id(username):

    conn = get_connection()

    try:

        user = conn.execute("""
            SELECT id
            FROM users
            WHERE username = ?
        """, (
            username.strip(),
        )).fetchone()

        if user:
            return user["id"]

        return None

    finally:

        conn.close()


# ============================================================
# SAVE / UPDATE USER INFORMATION
# ============================================================

def save_user_information(
    username,
    full_name,
    email,
    phone,
    alternate_phone="",
    date_of_birth="",
    gender="",
    address="",
    city="",
    state="",
    pincode="",
    occupation="",
    monthly_salary=0
):

    conn = get_connection()

    try:

        # ----------------------------------------------------
        # FIND USER
        # ----------------------------------------------------

        user = conn.execute("""
            SELECT id
            FROM users
            WHERE username = ?
        """, (
            username.strip(),
        )).fetchone()

        if user is None:

            print("❌ User not found.")

            return False

        user_id = user["id"]

        # ----------------------------------------------------
        # CHECK EXISTING INFORMATION
        # ----------------------------------------------------

        existing = conn.execute("""
            SELECT id
            FROM user_information
            WHERE user_id = ?
        """, (
            user_id,
        )).fetchone()

        # ----------------------------------------------------
        # UPDATE
        # ----------------------------------------------------

        if existing:

            conn.execute("""
                UPDATE user_information

                SET
                    username = ?,
                    full_name = ?,
                    email = ?,
                    phone = ?,
                    alternate_phone = ?,
                    date_of_birth = ?,
                    gender = ?,
                    address = ?,
                    city = ?,
                    state = ?,
                    pincode = ?,
                    occupation = ?,
                    monthly_salary = ?,
                    updated_at = CURRENT_TIMESTAMP

                WHERE user_id = ?

            """, (

                username,

                full_name,

                email,

                phone,

                alternate_phone,

                date_of_birth,

                gender,

                address,

                city,

                state,

                pincode,

                occupation,

                monthly_salary,

                user_id
            ))

        # ----------------------------------------------------
        # INSERT
        # ----------------------------------------------------

        else:

            conn.execute("""
                INSERT INTO user_information (

                    user_id,

                    username,

                    full_name,

                    email,

                    phone,

                    alternate_phone,

                    date_of_birth,

                    gender,

                    address,

                    city,

                    state,

                    pincode,

                    occupation,

                    monthly_salary

                )

                VALUES (

                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?

                )

            """, (

                user_id,

                username,

                full_name,

                email,

                phone,

                alternate_phone,

                date_of_birth,

                gender,

                address,

                city,

                state,

                pincode,

                occupation,

                monthly_salary
            ))

        conn.commit()

        print("✅ User information saved successfully.")

        return True

    except Exception as e:

        conn.rollback()

        print(
            "❌ Error saving user information:",
            e
        )

        return False

    finally:

        conn.close()


# ============================================================
# GET USER INFORMATION
# ============================================================

def get_user_information(username):

    conn = get_connection()

    try:

        information = conn.execute("""
            SELECT *
            FROM user_information
            WHERE username = ?
        """, (
            username.strip(),
        )).fetchone()

        if information:

            return dict(information)

        return None

    finally:

        conn.close()


# ============================================================
# DELETE USER INFORMATION
# ============================================================

def delete_user_information(username):

    conn = get_connection()

    try:

        cursor = conn.execute("""
            DELETE FROM user_information
            WHERE username = ?
        """, (
            username.strip(),
        ))

        conn.commit()

        return cursor.rowcount > 0

    except Exception as e:

        conn.rollback()

        print(
            "❌ Error deleting user information:",
            e
        )

        return False

    finally:

        conn.close()


# ============================================================
# SAVE LOAN APPLICATION
# ============================================================

def save_application(
    username,
    applicant_id,
    monthly_income,
    existing_loan_amount,
    existing_emi,
    credit_score,
    employment_experience,
    requested_loan_amount,
    requested_tenure,
    other_monthly_commitments,
    result
):

    conn = get_connection()

    try:

        # ----------------------------------------------------
        # FIND USER
        # ----------------------------------------------------

        user = conn.execute("""
            SELECT id
            FROM users
            WHERE username = ?
        """, (
            username,
        )).fetchone()

        if user is None:

            print("❌ Cannot save loan: user not found.")

            return False

        user_id = user["id"]

        # ----------------------------------------------------
        # INSERT APPLICATION
        # ----------------------------------------------------

        cursor = conn.execute("""
            INSERT INTO loan_applications (

                user_id,
                username,
                applicant_id,
                monthly_income,
                existing_loan_amount,
                existing_emi,
                credit_score,
                employment_experience,
                requested_loan_amount,
                requested_tenure,
                other_monthly_commitments,
                risk_score,
                classification,
                recommendation,
                decision_reason,
                affordability_status,
                affordability_message,
                financial_analysis,
                risk_components,
                reasons

            )

            VALUES (

                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?

            )

        """, (

            user_id,

            username,

            applicant_id,

            monthly_income,

            existing_loan_amount,

            existing_emi,

            credit_score,

            employment_experience,

            requested_loan_amount,

            requested_tenure,

            other_monthly_commitments,

            result.get("risk_score"),

            result.get("classification"),

            result.get("recommendation"),

            result.get("decision_reason"),

            result.get("affordability_status"),

            result.get("affordability_message"),

            json.dumps(
                result.get(
                    "financial_analysis",
                    {}
                )
            ),

            json.dumps(
                result.get(
                    "risk_components",
                    {}
                )
            ),

            json.dumps(
                result.get(
                    "reasons",
                    []
                )
            )
        ))

        conn.commit()

        print(
            "✅ Loan application saved successfully."
        )

        return cursor.lastrowid

    except Exception as e:

        conn.rollback()

        print(
            "❌ Error saving application:",
            e
        )

        return False

    finally:

        conn.close()


# ============================================================
# OLD FUNCTION NAME
# ============================================================

def save_loan_application(*args, **kwargs):

    return save_application(
        *args,
        **kwargs
    )


# ============================================================
# GET HISTORY
# ============================================================

def get_history(username):

    conn = get_connection()

    try:

        applications = conn.execute("""
            SELECT *
            FROM loan_applications

            WHERE username = ?

            ORDER BY id DESC

        """, (
            username,
        )).fetchall()

        return [
            dict(application)
            for application in applications
        ]

    finally:

        conn.close()


# ============================================================
# OLD FUNCTION NAME
# ============================================================

def get_loan_history(username):

    return get_history(username)


# ============================================================
# GET SINGLE APPLICATION
# ============================================================

def get_application(
    application_id,
    username
):

    conn = get_connection()

    try:

        application = conn.execute("""
            SELECT *
            FROM loan_applications

            WHERE id = ?

            AND username = ?

        """, (
            application_id,
            username
        )).fetchone()

    finally:

        conn.close()

    if application is None:
        return None

    application = dict(application)

    # --------------------------------------------------------
    # FINANCIAL ANALYSIS
    # --------------------------------------------------------

    try:

        application["financial_analysis"] = json.loads(
            application.get(
                "financial_analysis"
            ) or "{}"
        )

    except Exception:

        application["financial_analysis"] = {}

    # --------------------------------------------------------
    # RISK COMPONENTS
    # --------------------------------------------------------

    try:

        application["risk_components"] = json.loads(
            application.get(
                "risk_components"
            ) or "{}"
        )

    except Exception:

        application["risk_components"] = {}

    # --------------------------------------------------------
    # REASONS
    # --------------------------------------------------------

    try:

        application["reasons"] = json.loads(
            application.get(
                "reasons"
            ) or "[]"
        )

    except Exception:

        application["reasons"] = []

    return application


# ============================================================
# DELETE APPLICATION
# ============================================================

def delete_application(
    application_id,
    username
):

    conn = get_connection()

    try:

        cursor = conn.execute("""
            DELETE FROM loan_applications

            WHERE id = ?

            AND username = ?

        """, (
            application_id,
            username
        ))

        conn.commit()

        return cursor.rowcount > 0

    except Exception as e:

        conn.rollback()

        print(
            "❌ Error deleting application:",
            e
        )

        return False

    finally:

        conn.close()


# ============================================================
# APPLICATION COUNT
# ============================================================

def get_application_count(username):

    conn = get_connection()

    try:

        result = conn.execute("""
            SELECT COUNT(*) AS total

            FROM loan_applications

            WHERE username = ?

        """, (
            username,
        )).fetchone()

        return result["total"]

    finally:

        conn.close()


# ============================================================
# DELETE ALL HISTORY
# ============================================================

def delete_all_history(username):

    conn = get_connection()

    try:

        cursor = conn.execute("""
            DELETE FROM loan_applications

            WHERE username = ?

        """, (
            username,
        ))

        conn.commit()

        return cursor.rowcount

    except Exception as e:

        conn.rollback()

        print(
            "❌ Error deleting history:",
            e
        )

        return 0

    finally:

        conn.close()


# ============================================================
# TEST DATABASE
# ============================================================

if __name__ == "__main__":

    init_db()

    print()

    print(
        "Database:",
        DB_PATH
    )

    print(
        "✅ Database ready."
    )