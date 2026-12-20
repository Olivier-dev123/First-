import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()
# Nyuma yo guhindura admin password, bika db
old = "if(adm) adm.password='nella8';"
new = "if(adm){ adm.password='nella8'; try{saveDb(db);}catch(e){} }"
if old in t:
    t = t.replace(old, new)
    print("FIX3 OK")
else:
    print("CHERCHE...")
    # gerageza ubundi buryo
    import re
    print(t[t.find("adm.password"):t.find("adm.password")+200])
p.write_text(t)
