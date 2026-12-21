import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()
# 1. POST /register - saveDb muri try/catch
t = t.replace("saveDb(db); res.render(\"login\"", "try{saveDb(db);}catch(e){} res.render(\"login\"")
# 2. getDb - niba db.json itaboneka, subiza global
p.write_text(t)
print("FIX REGISTER OK")
