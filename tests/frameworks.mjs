// No dependencies. Run from any directory with Node.js 18+.
import assert from 'node:assert/strict';
import {readFileSync,readdirSync} from 'node:fs';
import {routeOptions,analysisPlan,measureReturns,bridge,reverseDCF,
  updateProbability,scenarioValue,residualIncome} from '../frameworks/engine.mjs';
const dir=new URL('../frameworks/',import.meta.url);
const read=path=>readFileSync(new URL(path,dir),'utf8');
const close=(a,b,t=1e-7)=>assert.ok(Number.isFinite(a)&&Math.abs(a-b)<t,a+' vs '+b);
const methods=new Set(),seen=new Set(),cases=new Set(),indirect=new Set();
for(const file of readdirSync(dir).filter(name=>name.endsWith('.md'))){
  const text=read(file),id=text.match(/^# (F\d\d) · /)?.[1];
  assert(!text.includes('[[F'));
  if(!id)continue;
  assert(!methods.has(id));methods.add(id);
  assert(read('index.md').includes(']('+file+')'));
  assert.equal((text.match(/^- \[ \] /gm)||[]).length,2);
  for(const part of ['Principle','Evidence to gather','Calculation','Decision rule','Worked example','Checks before relying on the result','Research and applications'])
    assert(text.includes('## '+part),file+' '+part);
  for(const [,name] of text.matchAll(/\]\(\.\.\/examples\/([a-z-]+)\.md\)/g))cases.add(name);
  for(const line of text.split('\n').filter(l=>/^\*\*(Primary reading list|Council evidence only)\*\*/.test(l))){
    for(const [,rid] of line.matchAll(/\[(R\d{3})\]/g)){
      assert(!seen.has(rid),rid);seen.add(rid);
      if(line.includes('Council evidence only'))indirect.add(rid);
    }
  }
}
assert.equal(methods.size,18);assert.equal(cases.size,6);
assert.equal(seen.size,184);
assert.deepEqual(indirect,new Set(['R015','R017','R024','R025','R027']));
for(let i=1;i<=184;i++)assert(seen.has('R'+String(i).padStart(3,'0')));
const used=new Set();let count=0;
for(const business of Object.keys(routeOptions.business))
for(const data of Object.keys(routeOptions.data))
for(const price of Object.keys(routeOptions.price))
for(const question of Object.keys(routeOptions.question)){
  const {ids,mode,limits,output}=analysisPlan({business,data,price,question});count++;
  assert.equal(ids.length,new Set(ids).size);
  assert.equal(ids.at(-1),'F15');assert(output&&limits.length);
  for(const id of ids){assert(methods.has(id));used.add(id);}
  const canPrice=data==='complete'&&price==='dated'&&business!=='insurer';
  assert.equal(['reverse','parts','residual'].includes(mode),canPrice);
  if(!canPrice)assert(!ids.includes('F11')&&!ids.includes('F14'));
  if(business==='insurer')assert.equal(mode,'specialist');
  if(business==='mixed')assert.equal(ids[0],'F18');
  if(business==='customer')assert(ids.includes('F07'));
  if(business==='lender'){
    assert.equal(ids[0],'F17');
    assert(!ids.some(id=>['F01','F02','F04','F10','F11'].includes(id)));
  }
  if(data!=='complete')assert(!ids.includes('F02'));
}
assert.equal(count,120);assert.deepEqual(used,methods);assert.throws(()=>analysisPlan({}));
const sample={profit:120,sales:1000,opening:700,closing:900,rate:.1};
const returns=measureReturns(sample);
close(returns.roic,.15);close(returns.roic,returns.margin*returns.turnover);close(returns.economicProfit,40);
assert.equal(returns.lagged,null);
close(measureReturns({...sample,opening:600,earliest:500,previousProfit:100,profit:115}).lagged,.15);
for(const earliest of [700,701,699.9])
  assert.equal(measureReturns({...sample,earliest,previousProfit:100,uncertainty:1}).lagged,null);
assert.equal(measureReturns({...sample,opening:-1000}).roic,null);
assert.throws(()=>measureReturns({...sample,sales:0}));
const claims={price:200,shares:5,debt:250,preferred:0,minorities:30,other:0,cash:80,stakes:0};
close(bridge(claims).enterprise,1200);
assert.throws(()=>bridge({...claims,cash:undefined}));
const dm={profit:3019.301640084084,enterprise:260386.48578864,rate:.11,incremental:.25,years:20};
const result=reverseDCF(dm);
close(result.growth,.240393722374);close(result.terminalShare,.971912110893);
close((result.repriced-(dm.enterprise-65.1959123*3956.80))/65.1959123,3956.8);
assert.equal(reverseDCF({...dm,rate:.12}).status,'out-of-range');
const cs=reverseDCF({profit:8798.805,enterprise:419920.33,years:15,incremental:.20,rate:.08});
close(cs.growth,.1752,.00005);
const equal={profit:100,enterprise:1000,years:8,rate:.10,incremental:.10};
assert.equal(reverseDCF(equal).status,'indeterminate');
assert.equal(reverseDCF({...equal,enterprise:1050}).status,'out-of-range');
for(const invalid of [{rate:0},{profit:-1},{years:2.5},{incremental:0},{enterprise:NaN}])
  assert.throws(()=>reverseDCF({...dm,...invalid}));
// Independently reconstruct EV as capital plus discounted economic profit.
// Existing capital earns the ending profit forever. New investments start earning next year.
let paths=0;
for(const years of [1,5,20,30])for(const rate of [.07,.12])
for(const incremental of [.04,.18,.25])for(const fraction of [0,.25,.9,1]){
  let capital=750,profit=100,pv=capital;
  for(let t=1;t<=years;t++){
    pv+=(profit-capital*rate)/(1+rate)**t;
    capital+=profit*fraction;profit*=1+fraction*incremental;
  }
  pv+=(profit-capital*rate)/rate/(1+rate)**years;
  const r=reverseDCF({profit:100,enterprise:pv,years,rate,incremental});
  assert.equal(r.status,'solved');close(r.growth,incremental*fraction);
  close(r.repriced/pv,1);paths++;
}
close(updateProbability(.2,.6,.2),12/28);
assert.equal(updateProbability(.2,0,0),null);
assert.throws(()=>updateProbability(1.1,.5,.1));
close(scenarioValue([{weight:.55,value:160},{weight:.45,value:60}]),115);
assert.throws(()=>scenarioValue([{weight:.9,value:45}]));
const bank=residualIncome({opening:100,rate:.13,years:[{profit:15,dividend:5,netIssue:0},
  {profit:15,dividend:4,netIssue:0}],tailPVAtEnd:0});
close(bank.schedule[0].residual,2);close(bank.schedule[1].book,110);close(bank.schedule[1].residual,.7);
close(bank.equity,5/1.13+(4+121)/1.13**2);
assert.throws(()=>residualIncome({opening:100,rate:.13,years:[],tailPVAtEnd:0}));
// Independent checks for the worked illustrations in the method sheets.
close(160*.75+30-70-15,65);close(132/366,.3607,.00005);
close(300000000/150,2000000);close(1.102/1.124-1,-.0196,.00005);
close((800-600*.9/1.1-500*.7/1.21)*1.331,26.4);
close(150*.1/(1-1.1**-5),39.57,.005);close(150*.11/(1-1.1**-5),43.53,.005);
close(840/(10-160/125),96.33,.005);close(.8*.12+.2*.08*.75,.108);
close(300000/(250000*.05),24);close((.7-1)**2,.09);close(730*20/365,40);
close(74671.29-.13*527987.61,6033,.5);close(500-80+.6*200-20,520);
console.log('Passed 18 methods, 36 checks, 184 paper mappings, 6 cases, '+count+' routes and '+paths+' independent DCF paths.');
