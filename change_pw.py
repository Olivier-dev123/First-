import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()
t = t.replace("admin123", "nella8")
p.write_text(t)
print("PASSWORD CHANGE OK")
