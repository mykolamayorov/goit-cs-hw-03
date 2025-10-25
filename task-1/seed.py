import psycopg2
from faker import Faker
import random

def seed_data():
    fake = Faker()
    conn = psycopg2.connect(
        dbname="task_manager",
        user="postgres",
        password="your_password",
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()

    # Додаємо статуси
    statuses = ['new', 'in progress', 'completed']
    for s in statuses:
        cur.execute("INSERT INTO status (name) VALUES (%s) ON CONFLICT (name) DO NOTHING;", (s,))

    # Додаємо користувачів
    for _ in range(10):
        fullname = fake.name()
        email = fake.unique.email()
        cur.execute("INSERT INTO users (fullname, email) VALUES (%s, %s);", (fullname, email))

    # Отримуємо id користувачів і статусів
    cur.execute("SELECT id FROM users;")
    user_ids = [row[0] for row in cur.fetchall()]
    cur.execute("SELECT id FROM status;")
    status_ids = [row[0] for row in cur.fetchall()]

    # Додаємо завдання
    for _ in range(20):
        title = fake.sentence(nb_words=4)
        description = fake.text(max_nb_chars=200)
        status_id = random.choice(status_ids)
        user_id = random.choice(user_ids)
        cur.execute("""
            INSERT INTO tasks (title, description, status_id, user_id)
            VALUES (%s, %s, %s, %s);
        """, (title, description, status_id, user_id))

    conn.commit()
    cur.close()
    conn.close()
    print("Таблиці заповнено даними!")

if __name__ == "__main__":
    seed_data()