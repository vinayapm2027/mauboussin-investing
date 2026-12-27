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
  const {ids,mode,limits,output}=analysisPlan({business,data,price,question,profitTest:'positive',unitTest:'operating'});count++;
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
// The planner gives evidence instructions, not completed accounting reconciliations.
const route=(business,data)=>analysisPlan({business,data,price:'dated',question:'price'});
const privateCo=route('customer','units');
assert.equal(privateCo.mode,'cohort');assert.match(privateCo.limits.join(' '),/Withhold payback/);
const partialBank=route('lender','partial');
assert.equal(partialBank.mode,'funding');assert.match(partialBank.limits.join(' '),/Withhold residual income/);
assert.match(route('mixed','complete').limits.join(' '),/Withhold a group total/);
assert.equal(route('mixed','partial').mode,'segment');
assert.equal(route('insurer','complete').mode,'specialist');
assert.throws(()=>analysisPlan({business:'lender',price:'dated',question:'price',data:'assumed'}));
assert.equal(route('mixed','complete').mode,'segment');
assert.equal(route('operator','complete').mode,'operations');
const ready={data:'complete',price:'dated',question:'price'};
for(const business of ['operator','customer']){
  const loss=analysisPlan({...ready,business,profitTest:'nonpositive'});
  assert.equal(loss.mode,'operations');assert(!loss.ids.includes('F11'));
  assert(analysisPlan({...ready,business,data:'partial'}).ids.includes('F03'));
}
const group=unitTest=>analysisPlan({...ready,business:'mixed',unitTest});
assert.equal(group('specialist').mode,'segment');assert(!group('specialist').ids.includes('F14'));
assert.equal(group('lender').mode,'parts');assert(group('lender').ids.includes('F17'));
assert.throws(()=>group('unknown'));
const sample={profit:120,sales:1000,opening:700,closing:900,rate:.1};
const returns=measureReturns(sample);
close(returns.roic,.15);close(returns.roic,returns.margin*returns.turnover);close(returns.economicProfit,40);
assert.equal(returns.lagged,null);
close(measureReturns({...sample,opening:600,earliest:500,previousProfit:100,profit:115}).lagged,.15);
for(const earliest of [700,701,699.9])
  assert.equal(measureReturns({...sample,earliest,previousProfit:100,uncertainty:1}).lagged,null);
assert.equal(measureReturns({...sample,opening:-1000}).roic,null);
assert.throws(()=>measureReturns({...sample,sales:0}));
for(const factor of [1e-6,1,1e6]){
  const tiny={...sample,sales:1000*factor,profit:120*factor};
  for(const [opening,closing] of [[-100,102],[0,20],[.0001,.0002]]){
    const r=measureReturns({...tiny,opening:opening*factor,closing:closing*factor});
    assert(r.warning);assert.equal(r.roic,null);assert.equal(r.turnover,null);
    assert.equal(r.economicProfit,null);close(r.margin,.12);
  }
}
const claims={minorityBasis:'market',price:200,shares:5,debt:250,preferred:0,minorities:30,other:0,cash:80,stakes:0};
close(bridge(claims).enterprise,1200);
assert.throws(()=>bridge({...claims,cash:undefined}));
assert.throws(()=>bridge({...claims,minorityBasis:undefined}));
assert.throws(()=>bridge({...claims,minorities:-30}));
assert(bridge({...claims,minorityBasis:'book-proxy',minorities:-30}).warning);
const proxy=bridge({...claims,minorityBasis:'book-proxy',minorities:100});
close(bridge({...claims,minorities:600}).enterprise-proxy.enterprise,500);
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
// Council stress case. A distant endpoint must never widen the near boundary.
const long={...equal,years:80,incremental:.6};
for(const factor of [1e-6,1,1e6]){
  const scaled={...long,profit:100*factor};
  for(const price of [500,999.999]){
    const result=reverseDCF({...scaled,enterprise:price*factor});
    assert.equal(result.status,'out-of-range');assert.equal(result.growth,null);
  }
  const floor=reverseDCF({...scaled,enterprise:1000*factor});
  assert.equal(floor.growth,0);close(floor.repriced/(1000*factor),1,1e-10);
  const inner=reverseDCF({...scaled,enterprise:1100*factor});
  assert.equal(inner.status,'solved');close(inner.repriced/(1100*factor),1,1e-10);
  assert.equal(reverseDCF({...scaled,enterprise:floor.high}).growth,.6);
  assert.equal(reverseDCF({...scaled,enterprise:floor.high*1.001}).status,'out-of-range');
}
// Declining values, and a root closer to full reinvestment than double precision permits.
const falling={...equal,years:80,rate:.60,incremental:.04};
assert.equal(reverseDCF({...falling,enterprise:1e-14}).status,'out-of-range');
const unstable=reverseDCF({...falling,enterprise:1e-11});
assert.equal(unstable.status,'precision-limit');assert.equal(unstable.growth,null);
const erosion=reverseDCF({...equal,incremental:.04,enterprise:800});
close(erosion.growth,.023290522309);close(erosion.reinvestment,.5822630577);
close(erosion.repriced,800);close(erosion.terminalShare,.7010680019);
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
// The current owners receive dividends less net issuance. The tail is measured at t=2.
const recap=residualIncome({opening:100,rate:.13,years:[{profit:15,dividend:5,netIssue:12},
  {profit:15,dividend:4,netIssue:-3}],tailPVAtEnd:10});
close(recap.schedule[1].closing,130);
close(recap.equity,(5-12)/1.13+(4+3+130+10)/1.13**2);
assert.throws(()=>residualIncome({opening:100,rate:.13,years:[{profit:15,dividend:5}],tailPVAtEnd:0}));
const checkBook=row=>residualIncome({opening:100,rate:.13,years:[{profit:15,dividend:5,netIssue:0,...row}],tailPVAtEnd:0});
assert.throws(()=>checkBook({dividend:114.9,minimumBook:10}),/floor/);
assert.throws(()=>checkBook({reportedClosing:112}),/Reconcile/);
close(checkBook({minimumBook:110,reportedClosing:110}).schedule[0].closing,110);
// Independent checks for the worked illustrations in the method sheets.
close(160*.75+30-70-15,65);close(132/366,.3607,.00005);
close(300000000/150,2000000);close(1.102/1.124-1,-.0196,.00005);
close((800-600*.9/1.1-500*.7/1.21)*1.331,26.4);
close(150*.1/(1-1.1**-5),39.57,.005);close(150*.11/(1-1.1**-5),43.53,.005);
close(840/(10-160/125),96.33,.005);close(.8*.12+.2*.08*.75,.108);
close(300000/(250000*.05),24);close((.7-1)**2,.09);close(730*20/365,40);
close(74671.29-.13*527987.61,6033,.5);close(500-80+.6*200-20,520);
close(500-80+200-.4*200-20,520); // Whole subsidiary less outside equity just once.
const delta=30-18,adjusted=measureReturns({...sample,profit:120+delta,opening:300+60,closing:300+72});
close(adjusted.roic,132/366);close(120-40,120+delta-(40+delta));
close((115-100)/(900-600),.05); // Contemporaneous diagnostic, distinct from the lagged 15%.
console.log('Passed 18 methods, 36 checks, 184 paper mappings, 6 cases, '+count+' routes and '+paths+' independent DCF paths.');
