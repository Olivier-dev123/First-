const express=require('express'),fs=require('fs'),path=require('path');const app=express();
app.set('view engine','ejs');app.set('views',path.join(__dirname,'../views'));
app.use(express.json());app.use(express.urlencoded({extended:true}));
app.use(express.static(path.join(__dirname,'../public')));
const DB=path.join(__dirname,'../db.json');
function getDb(){try{let d=JSON.parse(fs.readFileSync(DB,'utf8'));d.products=d.products||[];d.customers=d.customers||[];d.sales=d.sales||[];d.debts=d.debts||[];return d;}catch(e){return{products:[],customers:[],sales:[],debts:[]}}}
function saveDb(d){fs.writeFileSync(DB,JSON.stringify(d,null,2));}
app.get('/',(req,res)=>res.render('index',{db:getDb()}));
app.get('/customers',(req,res)=>res.render('customers',{db:getDb()}));
app.get('/products',(req,res)=>res.render('products',{db:getDb()}));
app.get('/sales',(req,res)=>res.render('sales',{db:getDb()}));
app.get('/debts',(req,res)=>res.render('debts',{db:getDb()}));
app.get('/shop',(req,res)=>res.render('shop',{db:getDb()}));
app.get('/reports',(req,res)=>res.render('reports',{db:getDb()}));
app.get('/rapport',(req,res)=>res.render('reports',{db:getDb()}));
app.post('/api/products',(req,res)=>{let db=getDb();db.products.push({id:Date.now().toString(),name:req.body.name,price:parseInt(req.body.price),stock:parseInt(req.body.stock||0)});saveDb(db);res.json({ok:true})});
app.delete('/api/products/:id',(req,res)=>{let db=getDb();db.products=db.products.filter(p=>p.id!=req.params.id);saveDb(db);res.json({ok:true})});
app.put('/api/products/:id',(req,res)=>{let db=getDb();let p=db.products.find(x=>x.id==req.params.id);if(p){if(req.body.name)p.name=req.body.name;if(req.body.price)p.price=parseInt(req.body.price);if(req.body.stock)p.stock=parseInt(req.body.stock);saveDb(db);}res.json({ok:true})});
app.post('/api/customers',(req,res)=>{let db=getDb();let {name,phone}=req.body;if(!name)return res.json({ok:false});if(!db.customers.find(c=>c.name.toLowerCase()===name.toLowerCase())){db.customers.push({id:Date.now().toString(),name:name.trim(),phone:phone||''});saveDb(db);}res.json({ok:true})});
app.post('/api/sell',(req,res)=>{let db=getDb();let {customer,product,qty,paid}=req.body;let q=parseInt(qty||1);let paidAmt=parseInt(paid||0);let p=db.products.find(x=>x.name===product);if(!p)return res.json({ok:false});if(p.stock<q)return res.json({ok:false,msg:'Stock insuffisant'});p.stock-=q;let total=p.price*q;let reste=total-paidAmt;db.sales.push({id:Date.now().toString(),customer,product,qty:q,total,paid:paidAmt,reste,date:new Date().toISOString().split('T')[0]});if(reste>0)db.debts.push({id:Date.now().toString(),customer,product,qty:q,total,paid:paidAmt,reste,date:new Date().toISOString().split('T')[0],status:'impayé'});if(!db.customers.find(c=>c.name===customer))db.customers.push({id:Date.now().toString(),name:customer});saveDb(db);res.json({ok:true});});
app.post('/api/debts/:id/pay',(req,res)=>{let db=getDb();let d=db.debts.find(x=>x.id===req.params.id);if(!d)return res.json({ok:false});let m=parseInt(req.body.montant||0);d.paid+=m;d.reste-=m;if(d.reste<=0){d.reste=0;d.status='payé';}saveDb(db);res.json({ok:true});});
app.listen(3000,()=>console.log('BUHINGA APK READY'));
module.exports=app;
