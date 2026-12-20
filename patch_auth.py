import pathlib
p = pathlib.Path("api/index.js")
t = p.read_text()

# 1. Kongeramo users muri defaultDb
if "users:" not in t:
    t = t.replace("sales: []", "sales: [], users: [{id:'admin1', name:'Admin', phone:'admin', password:'admin123', role:'admin', approved:true}]")

# 2. Helpers + middleware - shyira nyuma ya app.use(express.json
auth_code = r'''
// --- AUTH ---
function getUser(req){
  try{
    let c = req.headers.cookie||"";
    let m = c.match(/buhinga_user=([^;]+)/);
    if(!m) return null;
    let id = Buffer.from(decodeURIComponent(m[1]), 'base64').toString();
    let db = getDb();
    return (db.users||[]).find(u=>u.id===id) || null;
  }catch(e){ return null; }
}
function setUser(res, user){
  let v = Buffer.from(user.id).toString('base64');
  res.setHeader('Set-Cookie', 'buhinga_user='+v+'; Path=/; HttpOnly; Max-Age=86400');
}
app.get("/login", (req,res)=> res.render("login", {db:getDb(), error:null}));
app.get("/register", (req,res)=> res.render("register", {db:getDb(), error:null}));
app.get("/logout", (req,res)=>{ res.setHeader('Set-Cookie','buhinga_user=; Path=/; Max-Age=0'); res.redirect("/login"); });
app.post("/register", (req,res)=>{
  let db=getDb(); db.users=db.users||[];
  let {name, phone, password} = req.body;
  if(!name||!phone||!password) return res.render("register",{db, error:"Uzuza byose"});
  if(db.users.find(u=>u.phone===phone)) return res.render("register",{db, error:"Iyi numero isanzwe ihari"});
  db.users.push({id:Date.now().toString(), name, phone, password, role:'client', approved:false});
  saveDb(db); res.render("login",{db, error:"Wiyandikishije! Tegereza admin akwakire."});
});
app.post("/login", (req,res)=>{
  let db=getDb(); let u=(db.users||[]).find(x=>x.phone===req.body.phone && x.password===req.body.password);
  if(!u) return res.render("login",{db, error:"Numero canke mot de passe siyo"});
  if(u.role==='client' && !u.approved) return res.render("login",{db, error:"Tegereza admin akwakire."});
  setUser(res,u); res.redirect(u.role==='admin' ? "/" : "/client");
});
app.get("/client", (req,res)=>{
  let u=getUser(req); if(!u) return res.redirect("/login");
  if(u.role==='admin') return res.redirect("/");
  let db=getDb();
  let myDebts=(db.debts||[]).filter(d=>d.customer && (d.customer.includes(u.name) || d.customer.includes(u.phone) || d.phone===u.phone));
  let mySales=(db.sales||[]).filter(s=>s.customer && (s.customer.includes(u.name) || s.customer.includes(u.phone)));
  res.render("client",{db, user:u, myDebts, mySales});
});
app.get("/admin/approvals", (req,res)=>{
  let u=getUser(req); if(!u||u.role!=='admin') return res.redirect("/login");
  res.render("approvals",{db:getDb(), user:u});
});
app.post("/admin/approve/:id", (req,res)=>{
  let u=getUser(req); if(!u||u.role!=='admin') return res.redirect("/login");
  let db=getDb(); let t=(db.users||[]).find(x=>x.id===req.params.id); if(t) t.approved=true; saveDb(db); res.redirect("/admin/approvals");
});
app.post("/admin/reject/:id", (req,res)=>{
  let u=getUser(req); if(!u||u.role!=='admin') return res.redirect("/login");
  let db=getDb(); db.users=(db.users||[]).filter(x=>x.id!==req.params.id); saveDb(db); res.redirect("/admin/approvals");
});
// Protection - nta winjira atarinjiye
app.use((req,res,next)=>{
  if(["/login","/register","/logout"].includes(req.path)) return next();
  if(req.path.startsWith("/api/") && req.path.includes("products")) { /* admin gusa bizaza */ }
  let u=getUser(req);
  if(!u) return res.redirect("/login");
  if(u.role==='client' && req.path!=="/client" && !req.path.startsWith("/logout")) return res.redirect("/client");
  req.user=u; next();
});
'''
if "--- AUTH ---" not in t:
    # shyira mbere ya app.get("/", 
    t = t.replace('app.get("/",', auth_code + '\napp.get("/",', 1)

p.write_text(t)
print("PATCH OK")

# Views
pathlib.Path("views/login.ejs").write_text("<h1>BUHINGA - Login</h1><% if(error){ %><p style='color:red'><%= error %></p><% } %><form method='POST' action='/login'><input name='phone' placeholder='Telephone / admin' required><br><input type='password' name='password' placeholder='Mot de passe' required><br><button>INJIRA</button></form><p><a href='/register'>Kwiyandikisha (Client)</a></p><p>Admin: admin / admin123 - hinda nyuma</p>")
pathlib.Path("views/register.ejs").write_text("<h1>Kwiyandikisha - Client</h1><% if(error){ %><p style='color:red'><%= error %></p><% } %><form method='POST' action='/register'><input name='name' placeholder='Izina ryawe' required><br><input name='phone' placeholder='Telephone' required><br><input type='password' name='password' placeholder='Mot de passe' required><br><button>IYANDIKISHE</button></form><p><a href='/login'>Subira kuri Login</a></p>")
pathlib.Path("views/client.ejs").write_text("<h1>Muraho <%= user.name %></h1><p>Telephone: <%= user.phone %></p><h2>Idette ryawe</h2><% myDebts.forEach(d=>{ %><p><%= d.customer %> - <%= d.amount %> FBu - <%= d.status||'' %></p><% }) %><% if(myDebts.length===0){ %><p>Nta dette ufise.</p><% } %><h2>Ibyo waguze</h2><% mySales.forEach(s=>{ %><p><%= JSON.stringify(s) %></p><% }) %><p><a href='/logout'>Sohoka</a></p>")
pathlib.Path("views/approvals.ejs").write_text("<h1>Abategereje kwemerwa</h1><% (db.users||[]).filter(u=>u.role==='client').forEach(u=>{ %><p><%= u.name %> - <%= u.phone %> - <%= u.approved?'YEMEWE':'TEGEREJE' %> <% if(!u.approved){ %><form method='POST' action='/admin/approve/<%= u.id %>' style='display:inline'><button>EMEZA</button></form><form method='POST' action='/admin/reject/<%= u.id %>' style='display:inline'><button>OYA</button></form><% } %></p><% }) %><p><a href='/'>Subira</a></p>")
print("VIEWS OK")
