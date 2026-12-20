import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()
# Hindura admin muri db isanzwe nayo
t = t.replace("if(!db.users.find(u=>u.phone==='admin')) db.users.push", "let adm=db.users.find(u=>u.phone==='admin'); if(adm) adm.password='nella8'; if(!adm) db.users.push")
# Save db nyuma yo guhindura admin muri getDb - shaka saveDb nyuma ya getDb
p.write_text(t)
print("FIX2 OK")

# Login nziza na CSS ya BUHINGA
login_html = """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>
body{margin:0;font-family:system-ui;background:#0f172a;display:flex;align-items:center;justify-content:center;min-height:100vh;padding:16px}
.card{background:#fff;width:100%;max-width:380px;border-radius:20px;padding:28px;box-shadow:0 20px 40px rgba(0,0,0,.3)}
.logo{font-size:32px;font-weight:900;color:#0f766e;text-align:center}
.sub{text-align:center;color:#64748b;margin:6px 0 20px}
input{width:100%;padding:13px 14px;margin:8px 0;border:1px solid #e2e8f0;border-radius:12px;font-size:16px;box-sizing:border-box}
button{width:100%;padding:14px;background:#0f766e;color:#fff;border:0;border-radius:12px;font-size:16px;font-weight:700;margin-top:10px}
.err{background:#fee2e2;color:#991b1b;padding:10px;border-radius:10px;font-size:14px;text-align:center}
a{color:#0f766e;text-decoration:none;font-weight:600}
.center{text-align:center;margin-top:14px}
</style></head><body><div class="card"><div class="logo">BUHINGA</div><div class="sub">Gestion Boutique - Injira</div>
<% if(error){ %><div class="err"><%= error %></div><% } %>
<form method="POST" action="/login"><input name="phone" placeholder="Téléphone / admin" required><input type="password" name="password" placeholder="Mot de passe" required><button>INJIRA →</button></form>
<div class="center"><a href="/register">Kwiyandikisha (Client) →</a></div></div></body></html>"""
pathlib.Path("views/login.ejs").write_text(login_html)

register_html = """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>
body{margin:0;font-family:system-ui;background:#0f172a;display:flex;align-items:center;justify-content:center;min-height:100vh;padding:16px}
.card{background:#fff;width:100%;max-width:380px;border-radius:20px;padding:28px}
.logo{font-size:28px;font-weight:900;color:#0f766e;text-align:center}.sub{text-align:center;color:#64748b;margin:6px 0 20px}
input{width:100%;padding:13px;margin:8px 0;border:1px solid #e2e8f0;border-radius:12px;font-size:16px;box-sizing:border-box}
button{width:100%;padding:14px;background:#0f766e;color:#fff;border:0;border-radius:12px;font-size:16px;font-weight:700;margin-top:10px}
.err{background:#fee2e2;color:#991b1b;padding:10px;border-radius:10px;font-size:14px;text-align:center}
a{color:#0f766e;text-decoration:none;font-weight:600}.center{text-align:center;margin-top:14px}
</style></head><body><div class="card"><div class="logo">BUHINGA</div><div class="sub">Kwiyandikisha - Client</div>
<% if(error){ %><div class="err"><%= error %></div><% } %>
<form method="POST" action="/register"><input name="name" placeholder="Izina ryawe" required><input name="phone" placeholder="Téléphone" required><input type="password" name="password" placeholder="Mot de passe" required><button>IYANDIKISHE</button></form>
<div class="center"><a href="/login">Subira kuri Login</a></div></div></body></html>"""
pathlib.Path("views/register.ejs").write_text(register_html)
print("CSS OK")
