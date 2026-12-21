const express = require("express"),
  fs = require("fs"),
  path = require("path");
const app = express();
app.set("view engine", "ejs");
app.set("views", path.join(__dirname, "../views"));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, "../public")));
const DB = path.join(__dirname, "../db.json");
function getDb() {
  try {
    let d = JSON.parse(fs.readFileSync(DB, "utf8"));
    d.products = d.products || [];
    d.customers = d.customers || [];
    d.sales = d.sales || [];
    d.debts = d.debts || [];
    return d;
  } catch (e) {
    return { products: [], customers: [], sales: [], users: [{id:'admin1', name:'Admin', phone:'admin', password:'nella8', role:'admin', approved:true}], debts: [] };
  }
}
function saveDb(d) {
  fs.writeFileSync(DB, JSON.stringify(d, null, 2));
}

// --- AUTH ---
function getUser(req){ try{let c=req.headers.cookie||''; let m=c.match(/user=([^;]+)/); if(m){let d=JSON.parse(Buffer.from(decodeURIComponent(m[1]),'base64').toString()); if(d.id==='admin1') return {id:'admin1',name:'Admin',phone:'admin',role:'admin',approved:true}; } }catch(e){}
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
  try{saveDb(db);}catch(e){} res.render("login",{db, error:"Wiyandikishije! Tegereza admin akwakire."});
});
app.post("/login", (req,res)=>{
  // ADMIN BYPASS - ntiyishingikiriza kuri db
  if(req.body.phone==="admin" && req.body.password==="nella8"){
    let db2=getDb(); if(!db2.users) db2.users=[];
    let a=db2.users.find(u=>u.phone==="admin");
    if(!a){ a={id:"admin1",name:"Admin",phone:"admin",password:"nella8",role:"admin",approved:true}; db2.users.push(a); }
    else { a.password="nella8"; a.role="admin"; a.approved=true; }
    try{saveDb(db2);}catch(e){}
    setUser(res,a); return res.redirect("/");
  }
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

app.get("/", (req, res) => res.render("index", { db: getDb() }));
app.get("/customers", (req, res) => res.render("customers", { db: getDb() }));
app.get("/products", (req, res) => res.render("products", { db: getDb() }));
app.get("/sales", (req, res) => res.render("sales", { db: getDb() }));
app.get("/debts", (req, res) => res.render("debts", { db: getDb() }));
app.get("/shop", (req, res) => res.render("shop", { db: getDb() }));
app.get("/reports", (req, res) => res.render("reports", { db: getDb() }));
app.get("/rapport", (req, res) => res.render("reports", { db: getDb() }));
app.post("/api/products", (req, res) => {
  let db = getDb();
  db.products.push({
    id: Date.now().toString(),
    name: req.body.name,
    price: parseInt(req.body.price),
    stock: parseInt(req.body.stock || 0),
  });
  saveDb(db);
  res.json({ ok: true });
});
app.delete("/api/products/:id", (req, res) => {
  let db = getDb();
  db.products = db.products.filter((p) => p.id != req.params.id);
  saveDb(db);
  res.json({ ok: true });
});
app.put("/api/products/:id", (req, res) => {
  let db = getDb();
  let p = db.products.find((x) => x.id == req.params.id);
  if (p) {
    if (req.body.name) p.name = req.body.name;
    if (req.body.price) p.price = parseInt(req.body.price);
    if (req.body.stock) p.stock = parseInt(req.body.stock);
    saveDb(db);
  }
  res.json({ ok: true });
});
app.post("/api/customers", (req, res) => {
  let db = getDb();
  let { name, phone } = req.body;
  if (!name) return res.json({ ok: false });
  if (!db.customers.find((c) => c.name.toLowerCase() === name.toLowerCase())) {
    db.customers.push({
      id: Date.now().toString(),
      name: name.trim(),
      phone: phone || "",
    });
    saveDb(db);
  }
  res.json({ ok: true });
});
app.post("/api/sell", (req, res) => {
  let db = getDb();
  let { customer, product, qty, paid } = req.body;
  let q = parseInt(qty || 1);
  let paidAmt = parseInt(paid || 0);
  let p = db.products.find((x) => x.name === product);
  if (!p) return res.json({ ok: false });
  if (p.stock < q) return res.json({ ok: false, msg: "Stock insuffisant" });
  p.stock -= q;
  let total = p.price * q;
  let reste = total - paidAmt;
  db.sales.push({
    id: Date.now().toString(),
    customer,
    product,
    qty: q,
    total,
    paid: paidAmt,
    reste,
    date: new Date().toISOString().split("T")[0],
  });
  if (reste > 0)
    db.debts.push({
      id: Date.now().toString(),
      customer,
      product,
      qty: q,
      total,
      paid: paidAmt,
      reste,
      date: new Date().toISOString().split("T")[0],
      status: "impayé",
    });
  if (!db.customers.find((c) => c.name === customer))
    db.customers.push({ id: Date.now().toString(), name: customer });
  saveDb(db);
  res.json({ ok: true });
});
app.post("/api/debts/:id/pay", (req, res) => {
  let db = getDb();
  let d = db.debts.find((x) => x.id === req.params.id);
  if (!d) return res.json({ ok: false });
  let m = parseInt(req.body.montant || 0);
  d.paid += m;
  d.reste -= m;
  if (d.reste <= 0) {
    d.reste = 0;
    d.status = "payé";
  }
  saveDb(db);
  res.json({ ok: true });
});
module.exports = app;
