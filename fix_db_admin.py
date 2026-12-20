import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()

old_start = t.find("if(req.body.phone===\"admin\"")
print(t[old_start-100:old_start+500])

# Simbuza bypass yose
import re
pattern = r"if\(req\.body\.phone===.*?return res\.redirect\(\"/\"\); \}"
new_bypass = """if(req.body.phone==="admin" && req.body.password==="nella8"){
    let db2=getDb(); if(!db2.users) db2.users=[];
    let a=db2.users.find(u=>u.phone==="admin");
    if(!a){ a={id:"admin1",name:"Admin",phone:"admin",password:"nella8",role:"admin",approved:true}; db2.users.push(a); }
    else { a.password="nella8"; a.role="admin"; a.approved=true; }
    saveDb(db2);
    setUser(res,a); return res.redirect("/");
  }"""
t2, n = re.subn(pattern, new_bypass, t, count=1, flags=re.DOTALL)
if n==1:
    p.write_text(t2)
    print("FIX DB ADMIN OK -", n)
else:
    print("PATTERN NTIBONETSE - n=", n)
