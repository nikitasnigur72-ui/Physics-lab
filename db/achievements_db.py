import sqlite3

def init_db():
    conn = sqlite3.connect('game.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS achievements (
        id integer PRIMARY KEY AUTOINCREMENT,
        name text UNIQUE,
        unlocked integer DEFAULT 0
        )
        ''')

    conn.commit()
    conn.close()

def unlock_achievement(name):
    conn = sqlite3.connect('game.db')
    cursor = conn.cursor()

    cursor.execute('''
    INSERT OR IGNORE INTO achievements (name, unlocked) VALUES (? , 1)''', (name,))

    cursor.execute('''
    UPDATE achievements SET unlocked=1 WHERE name=?''',(name,))

    conn.commit()
    conn.close()

def is_unlocked(name):
    conn = sqlite3.connect('game.db')
    cursor = conn.cursor()

    cursor.execute('''
    select unlocked from achievements where name=?
    ''',(name,))

    result = cursor.fetchone()
    conn.close()

    if result:
        return result[0] == 1
    return False