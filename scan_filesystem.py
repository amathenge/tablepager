import os
import sqlite3

db = sqlite3.connect("filesystem.db")
db.row_factory = sqlite3.Row
cur = db.cursor()

sql_folders = "insert into folders (folder) values (?)"
sql_files = "insert into files (folder, filename) values (?, ?)"

last_id = 0

for r, d, f in os.walk("/home/andrew"):
    if "/." not in r:
        cur.execute(sql_folders, (r,))
        db.commit()
        last_id = cur.lastrowid
        for filename in f:
            if filename[0] != ".":
                cur.execute(sql_files, (last_id, filename))
                db.commit()

db.close()

