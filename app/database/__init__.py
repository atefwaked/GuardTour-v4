from database.connection import get_connection


def init_database():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("SELECT version();")

    version = cur.fetchone()

    print(version)

    cur.close()
    conn.close()


if __name__ == "__main__":
    init_database()