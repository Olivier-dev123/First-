import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()
old = "function getUser(req){"
if "admin1" not in t.split("function getUser")[1][:500]:
    # Shyira admin check imbere muri getUser
    t = t.replace(
        "function getUser(req){",
        "function getUser(req){ try{let c=req.headers.cookie||''; let m=c.match(/user=([^;]+)/); if(m){let d=JSON.parse(Buffer.from(decodeURIComponent(m[1]),'base64').toString()); if(d.id==='admin1') return {id:'admin1',name:'Admin',phone:'admin',role:'admin',approved:true}; } }catch(e){}"
    )
    p.write_text(t)
    print("GETUSER FIX OK")
else:
    print("DEJA")
