import sqlite3
from pprint import pprint

db = sqlite3.connect("filesystem.db")
db.row_factory = sqlite3.Row
cur = db.cursor()

sql = """
    select d.id did, d.folder, f.id fid, f.filename
    from folders d left join files f
    on d.id = f.folder order by d.id asc, f.id asc
"""

cur.execute(sql)

data = cur.fetchall()

alldata = []
folder = {}
files = []
last_id = 0
for row in data:
    if row["did"] == last_id:
        if row["filename"]:
            files.append(row["filename"])
    elif last_id == 0:
        folder = {"id": row["did"], "folder": row["folder"] }
        if row["filename"]:
            files.append(row["filename"])
        last_id = row["did"]
    else:
        if len(files) > 0:
            folder.update({"files": files})
        else:
            folder.update({"files": None})
        alldata.append(folder.copy())
        del folder
        del files
        folder = {"id": row["did"], "folder": row["folder"]}
        files = []
        last_id = row["did"]
        if row["filename"]:
            files.append(row["filename"])

# append last one.

if len(files) > 0:
    folder.update({"files": files})
else:
    folder.update({"files": None})
alldata.append(folder.copy())

pprint(alldata[:20])

