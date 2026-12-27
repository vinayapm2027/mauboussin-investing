// Reproduce the historical Avenue Supermarts exercise in dmart.md. No network or packages.
import assert from 'node:assert/strict';
function analyseIndia({price=3956.80, wacc=.11, roiic=.25, years=20, cashFraction=0, depositPolicy='retain', fixedTax=null}={}) {
  if (!['retain','current','all'].includes(depositPolicy) || ![price,wacc,roiic,years,cashFraction].every(Number.isFinite) || price<=0 ||
      !Number.isInteger(years) || years<1 || years>60 || wacc<=0 || roiic<=wacc ||
      cashFraction<0 || cashFraction>1 || (fixedTax!==null &&
      (!Number.isFinite(fixedTax)||fixedTax<0||fixedTax>=1))) throw Error('Invalid assumptions. Return on new investment must exceed WACC.');
  // Consolidated figures in INR crore. Keep working cash in capital unless explicitly varied.
  const rows=[
    [2024,50788.83,3461.33,58.13,146.45,925.72,18697.34,0,399.24,192.92,.01,106.66,337.12],
    [2025,59358.05,3672.67,69.45,124.31,965.22,21426.70,0,555.79,263.83,2.01,1.25,355.48],
    [2026,68820.74,4081.62,142.05,74.10,1111.76,24462.36,965.27,1142.54,317.18,2.01,2,283.71]
  ].map(([year,sales,pbt,finance,other,taxes,equity,borrow,longLease,shortLease,longInv,shortInv,cash])=>{
    const ebit=pbt+finance-other, tax=fixedTax??taxes/pbt;
    // Alternative deposit exclusions. Retain lien, regulatory-security and escrow balances.
    const [short,medium,long]={2024:[934.65,300.12,101.61],2025:[335.78,1.63,.61],2026:[481.87,2.54,.07]}[year];
    const excluded=depositPolicy==='all'?short+medium+long:depositPolicy==='current'?short:0;
    const capital=equity+borrow+longLease+shortLease-longInv-shortInv-cashFraction*cash-excluded;
    return {year,sales,ebit,tax,equity,capital,nopat:ebit*(1-tax)};
  });
  const [a,b,c]=rows, average=(b.capital+c.capital)/2;
  const shares=651959123/1e7, marketCap=shares*price, nci=-1.68;
  const ev=marketCap+nci+c.capital-c.equity, target=ev/c.nopat;
  // At t=1 the previous year's profit recurs. Investment at t first earns at t+1.
  function multiple(g){
    let pv=0;
    for(let t=1;t<=years;t++) pv+=(1+g)**(t-1)*(1-g/roiic)/(1+wacc)**t;
    return pv+((1+g)/(1+wacc))**years/wacc;
  }
  let lo=0,hi=roiic,implied=null;
  if (target>=multiple(lo)-1e-10 && target<=multiple(hi)+1e-10) {
    for(let i=0;i<80;i++){
      const g=(lo+hi)/2;
      if(multiple(g)<target) lo=g; else hi=g;
    }
    implied=(lo+hi)/2;
  }
  return {rows,shares,marketCap,ev,target,average,margin:c.nopat/c.sales,turnover:c.sales/average,
    roic:c.nopat/average,prior:b.nopat/((a.capital+b.capital)/2),
    lagged:(c.nopat-b.nopat)/(b.capital-a.capital),sameYear:(c.nopat-b.nopat)/(c.capital-b.capital),
    growth:c.nopat/b.nopat-1,profit:c.nopat-wacc*average,implied,min:multiple(0),max:multiple(roiic),
    terminalShare:implied===null?null:((1+implied)/(1+wacc))**years/wacc/target,
    scale:implied===null?null:(1+implied)**years,solved:implied===null?null:multiple(implied)};
}

const testIndia=analyseIndia();
const near=(actual,expected)=>assert.ok(Math.abs(actual-expected)<1e-7,actual+' vs '+expected);
const m=testIndia;
near(m.average,24563.20);
near(m.rows[2].nopat,3019.301640084084);
near(m.roic,m.margin*m.turnover);
near(m.lagged,.115120039956);
near(m.ev,260386.48578864);
near(m.target,86.2406333742);
near(m.implied,.240393722374);
near(m.terminalShare,.971912110893);
near((m.solved*m.rows[2].nopat-m.ev+m.marketCap)/m.shares,3956.80);
assert.equal(analyseIndia({years:15}).implied,null);
assert.equal(analyseIndia({roiic:.20}).implied,null);
assert.equal(analyseIndia({wacc:.12}).implied,null);
near(analyseIndia({cashFraction:1}).roic,.124540126771);
near(analyseIndia({depositPolicy:'current'}).lagged,.096278811696);
const adjusted=analyseIndia({depositPolicy:'all'});
near(adjusted.lagged,.08680201741866);
near(adjusted.roic,.12501274804246);
near(adjusted.ev,259902.00578864);
near(adjusted.implied,.24025089087936);
assert.throws(()=>analyseIndia({depositPolicy:'invalid'}));
near(analyseIndia({fixedTax:.26}).lagged,.128585890603);
for(const a of [{years:1.5},{wacc:.25},{cashFraction:-1},{price:0},{fixedTax:1}])
  assert.throws(()=>analyseIndia(a));
console.table(m.rows);
console.log(m);
for(const params of [{years:15},{roiic:.20},{},{years:25},{roiic:.30},{wacc:.10},{wacc:.12},
                     {cashFraction:1},{depositPolicy:'current'},{depositPolicy:'all'},{fixedTax:.26}]){
  const {implied:g,solved,target,max,roic,lagged,scale}=analyseIndia(params);
  const {wacc:w=.11,roiic:r=.25,years:h=20}=params;
  near(max,((1+r)/(1+w))**h/w);
  if(g!==null){
    // Independent check by discounting each investment's perpetual economic profit.
    let value=1/w;
    for(let t=1;t<=h;t++)value+=(1+g)**(t-1)*(g/r)*(r-w)/w/(1+w)**t;
    near(value,target);
    near(solved,target);
  }
  console.log({params,target,max,g,scale,roic,lagged});
}
