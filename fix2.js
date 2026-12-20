const fs=require('fs');
let db=JSON.parse(fs.readFileSync('db.json','utf8'));
db.customers=(db.customers||[]).map(c=>{
  c.name=c.name.replace(/[\u{1F600}-\u{1F64F}\u{1F300}-\u{1F5FF}\u{1F680}-\u{1F6FF}\u{2600}-\u{26FF}\u{2700}-\u{27BF}🐔💳📦👥📊🔔☰]/gu,'').trim();
  return c;
});
db.sales=(db.sales||[]).forEach(s=>{ s.customer=s.customer.replace(/[\u{1F600}-\u{1F64F}\u{1F300}-\u{1F5FF}\u{1F680}-\u{1F6FF}\u{2600}-\u{26FF}\u{2700}-\u{27BF}🐔💳📦👥📊🔔☰]/gu,'').trim(); });
fs.writeFileSync('db.json',JSON.stringify(db,null,2));
console.log('Emoji deleted:',db.customers);
