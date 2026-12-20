import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()

# 1. Reba uko session ibikwa - ligne 57-59
lines = t.splitlines()
for i,l in enumerate(lines[50:62], start=51):
    print(i, l)

# 2. Shyira ADMIN BYPASS imbere ya db lookup
old = 'app.post("/login", (req,res)=>{'
new = '''app.post("/login", (req,res)=>{
  // ADMIN BYPASS - ntiyishingikiriza kuri db
  if(req.body.phone==='admin' && req.body.password==='nella8'){
    req.session.user={id:'admin1', name:'Admin', phone:'admin', role:'admin', approved:true};
    return res.redirect('/');
  }'''
if old in t and "ADMIN BYPASS" not in t:
    t = t.replace(old, new)
    p.write_text(t)
    print("BYPASS INJIYE OK")
elif "ADMIN BYPASS" in t:
    print("BYPASS YARI IHARI")
else:
    print("PATTERN NTIBONETSE")
