import sqlite3

def add_publisher(cursor, publisher_id, publisher_name):
    try:
        cursor.execute("INSERT INTO Publishers (publisher_id,publisher_name) VALUES (?,?)", (publisher_id, publisher_name,))
    except sqlite3.IntegrityError:
        print(f"Publisher named {publisher_name} is already in the database.")
def add_magazine(cursor, name, publisher_id):
    try:
        cursor.execute("SELECT * FROM Publishers WHERE publisher_id = ?", (publisher_id,))
        results = cursor.fetchall()
        if len(results) > 0:
            publisher_id = results[0][0]
        else:
            print(f"There was no Publisher named {publisher_id}.")
            return
        cursor.execute("INSERT INTO Magazines (name, publisher_id) VALUES (?,?)", (name, publisher_id))
    except sqlite3.IntegrityError:
        print(f"Magazine named {name} is already in the database.")
def add_subscriber(cursor, name, address):
    try:
        cursor.execute("INSERT INTO Subscribers (name, address) VALUES (?,?)", (name, address))
    except sqlite3.IntegrityError:
        print(f"subscriber named {name} is already in the database.")

def add_subscription(cursor, subscriber, magazine, publisher):

    cursor.execute("SELECT * FROM Magazines WHERE name = ?", (magazine,))
    results = cursor.fetchall()
    if len(results) > 0:
        magazine_id = results[0][0]
    else:
        print(f"There was no magazine_id named {magazine}.")
        return
    
    cursor.execute("SELECT * FROM Publishers WHERE publisher_name = ?", (publisher,))
    results = cursor.fetchall()
    if len(results) > 0:
        publisher_id = results[0][0]
    else:
        print(f"There was no Publisher named {publisher}.")
        return
    
    cursor.execute("SELECT * FROM Subscribers WHERE name = ?", (subscriber,))
    results = cursor.fetchall()
    if len(results) > 0:
        subscriber_id = results[0][0]
    else:
        print(f"There was no subscriber named {subscriber_id}.")
        return
    
    cursor.execute("SELECT * FROM Subscriptions WHERE  subscriber_id = ? AND magazine_id = ? AND publisher_id = ?", (subscriber_id, magazine_id, publisher_id, ))
    results = cursor.fetchall()
    if len(results) > 0:
        print(f"subscriber {subscriber} is already subscribed in magazine {magazine}.")
        return
    else:
        cursor.execute("INSERT INTO Subscriptions (subscriber_id, magazine_id, publisher_id) VALUES (?, ?, ?)", (subscriber_id, magazine_id, publisher_id))



with  sqlite3.connect("../db/magazines.db") as conn:
    cursor= conn.cursor()
    conn.execute("PRAGMA foreign_keys = 1")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Publishers (
            publisher_id INTEGER PRIMARY KEY,
            publisher_name TEXT NOT NULL UNIQUE
        )
        """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Magazines (
            magazine_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            publisher_id INTEGER,
            FOREIGN KEY (publisher_id) REFERENCES Publishers (publisher_id)  
        )
        """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )
        """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            magazine_id INTEGER,
            publisher_id INTEGER,
            subscriber_id INTEGER,           
            FOREIGN KEY (subscriber_id) REFERENCES Subscribers (subscriber_id),
            FOREIGN KEY (magazine_id) REFERENCES Magazines (magazine_id),
            FOREIGN KEY (publisher_id) REFERENCES Publishers (publisher_id)
        )
        """)
    
    add_publisher(cursor, 1,'Roger Daily')
    add_publisher(cursor,2, 'Tribune')
    add_publisher(cursor, 3, 'Durhamlite')

    add_subscriber(cursor, 'Alice', 'down the street')  
    add_subscriber(cursor, 'Bob', 'up the street')
    add_subscriber(cursor, 'Charlie',  'aroudn the corner')

    add_magazine(cursor, 'Readers Digest', 1)
    add_magazine(cursor, 'Vanity Fair', 2)
    add_magazine(cursor, 'Vogue', 3)


    add_subscription(cursor, "Alice",'Readers Digest', 'Roger Daily')
    add_subscription(cursor, "Alice", "Vanity Fair", 'Tribune')
    add_subscription(cursor, "Bob", 'Readers Digest', 'Roger Daily')
    add_subscription(cursor, "Bob", "Vogue", 'Durhamlite')
    add_subscription(cursor, "Charlie", "Readers Digest", 'Roger Daily')
            # cursor.execute("INSERT INTO Subscriptions (subscriber_id, magazine_id, publisher_id) VALUES (?, ?, ?)", (subscriber_id, magazine_id, publisher_id))
    conn.commit()
    # conn.close()

    # Query for all records in Subscriptions
    cursor.execute("SELECT * FROM Subscriptions" )
    results = cursor.fetchall()
    for row in results:
        print(row)
    #Sorted name
    cursor.execute("SELECT * FROM Magazines ORDER BY name" )
    results = cursor.fetchall()
    for row in results:
        print(row)
    #all x publisher name
    cursor.execute("""SELECT Magazines.name FROM Magazines JOIN Publishers ON Magizines.publisher_id = Publishers.id WHERE publisher_name=Durhamlite""")
    results = cursor.fetchall()
    for row in results:
        print(row)