from flask import Flask, render_template, g
import sqlite3

app = Flask(__name__)

def get_db():
    if not hasattr(g, "filesystem_db"):
        g.filesystem_db = sqlite3.connect("filesystem.db")
        g.filesystem_db.row_factory = sqlite3.Row

    return g.filesystem_db

@app.teardown_appcontext
def close_db(error):
    db = g.pop('filesystem_db', None)
    if db:
        db.close()

@app.route("/", defaults={"page": 1})
@app.route("/<int:page>")
def home(page):
    db = get_db()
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
            rows = len(files)
            if rows > 0:
                folder.update({"rows": rows, "files": files})
            else:
                folder.update({"rows": 0, "files": None})
            alldata.append(folder.copy())
            del folder
            del files
            folder = {"id": row["did"], "folder": row["folder"]}
            files = []
            last_id = row["did"]
            if row["filename"]:
                files.append(row["filename"])

    rows = len(files)
    if rows > 0:
        folder.update({"rows": rows, "files": files})
    else:
        folder.update({"rows": rows, "files": None})
    alldata.append(folder.copy())    

    # calc if there are more pages.
    total_rows = len(alldata)
    # page = 2
    pagecount = 20
    total_pages = total_rows // pagecount
    if total_rows % pagecount > 0:
        total_pages += 1
    page_start = (page-1)*pagecount
    page_end = page_start+pagecount
    if page > 1:
        prev_page = True
    else:
        prev_page = False
    if total_rows > (pagecount * page):
        next_page = True
    else:
        next_page = False

    return render_template("filesystem.html", filesystem=alldata[page_start:page_end], total_pages=total_pages, page=page, prev_page=prev_page, next_page=next_page)

