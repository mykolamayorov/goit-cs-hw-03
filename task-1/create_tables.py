import psycopg2

def create_tables():
    conn = psycopg2.connect(
        dbname="task_manager",
        user="postgres",
        password="your_password",
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()

    # Видаляємо старі таблиці
    cur.execute("""
        DROP TABLE IF EXISTS tasks CASCADE;
        DROP TABLE IF EXISTS users CASCADE;
        DROP TABLE IF EXISTS status CASCADE;
    """)

    # Створюємо таблицю users
    cur.execute("""
        CREATE TABLE users (
            id SERIAL PRIMARY KEY,
            fullname VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL
        );
    """)

    # Створюємо таблицю status
    cur.execute("""
        CREATE TABLE status (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50) UNIQUE NOT NULL
        );
    """)

    # Створюємо таблицю tasks
    cur.execute("""
        CREATE TABLE tasks (
            id SERIAL PRIMARY KEY,
            title VARCHAR(100) NOT NULL,
            description TEXT,
            status_id INTEGER REFERENCES status(id),
            user_id INTEGER REFERENCES users(id) ON DELETE CASCADE
        );
    """)

    conn.commit()
    cur.close()
    conn.close()
    print("Таблиці створено успішно!")

if __name__ == "__main__":
    create_tables()