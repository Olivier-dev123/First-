import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()
old = "req.session.user={id:\"admin1\",name:\"Admin\",phone:\"admin\",role:\"admin\",approved:true};"
new = "setUser(res,{id:\"admin1\",name:\"Admin\",phone:\"admin\",role:\"admin\",approved:true});"
if old in t:
    t = t.replace(old, new)
    p.write_text(t)
    print("SESSION FIX OK")
else:
    print("CHERCHE")
    print(t[t.find("nella8")-100:t.find("nella8")+300])
