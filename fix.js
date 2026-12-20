const fs=require('fs');
let db=JSON.parse(fs.readFileSync('db.json','utf8'));
if(!db.customers) db.customers=[];
if(!db.debts) db.debts=[];
if(!db.sales) db.sales=[];
fs.writeFileSync('db.json',JSON.stringify(db,null,2));
console.log('Fix OK',db);
