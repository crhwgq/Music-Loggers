import os
import sqlite3
import csv

db_filename = "musiclogger.db"
db_is_new = not os.path.exists(db_filename)
conn = sqlite3.connect(db_filename)
cursor = conn.cursor()

#Creates the database if it recongizes a first-time spin up
if(db_is_new):
    print("Instantiating Database")
    with open("setup.sql", "rt") as f:
        schema = f.read()
    conn.executescript(schema)
    #Dummy Data Galore (thx Heath)
    with open("data/users.csv", mode = 'r') as f:
        csvFile = csv.reader(f)
        for line in csvFile:
            cursor.execute("INSERT INTO Users VALUES (?, ?, ?, ?)", (line[0], line[1], int(line[2]), line[3]))
            conn.commit()
    with open("data/artists.csv", mode = 'r') as f:
        csvFile = csv.reader(f)
        for line in csvFile:
            cursor.execute("INSERT INTO Artist_Band VALUES (?, ?)", (line[0], line[1]))
            conn.commit()
    with open("data/releases.csv", mode = 'r') as f:
        csvFile = csv.reader(f)
        for line in csvFile:
            cursor.execute("INSERT INTO Releases VALUES (?, ?, ?, ?, ?, ?, ?)", (int(line[0]), line[1], line[2], int(line[3]), line[4], line[5], float(line[6])))
            conn.commit()
    with open("data/songs.csv", mode = 'r') as f:
        csvFile = csv.reader(f)
        for line in csvFile:
            cursor.execute("INSERT INTO Song VALUES (?, ?, ?, ?, ?, ?)", (int(line[0]), line[1], int(line[2]), int(line[3]), line[4], int(line[5])))
            conn.commit()

#Login is start menu essentially
import queries
queries.login_menu()
conn.close()