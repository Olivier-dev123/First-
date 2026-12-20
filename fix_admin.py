import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()
# Shyira admin muri getDb niba nta users
old = "return db;"
new = """if(!db.users) db.users=[{id:'admin1', name:'Admin', phone:'admin', password:'admin123', role:'admin', approved:true}];
  if(!db.users.find(u=>u.phone==='admin')) db.users.push({id:'admin1', name:'Admin', phone:'admin', password:'admin123', role:'admin', approved:true});
  return db;"""
if "if(!db.users)" not in t:
    t = t.replace(old, new, 1)
    p.write_text(t)
    print("FIX OK")
else:
    print("DEJA FIXE")
