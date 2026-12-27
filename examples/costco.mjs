// USD millions, except for price and shares in millions. See costco.md for provenance and limitations.
import assert from 'node:assert/strict';
function analyse({cashShare=0.02,wacc=0.08,roiic=0.20,years=15,target}={}) {
  if (![cashShare,wacc,roiic,years].every(Number.isFinite) || !Number.isInteger(years) || years<1 || years>60 || wacc<=0 || roiic<=wacc || cashShare<0 || cashShare>1 || (target!==undefined && (!Number.isFinite(target)||target<=0))) throw Error('Check the input bounds. This model requires returns above WACC.');
  const rows = [
    [2024,254453,9285,.244,23622,103,5794,147,1351,9906,1238],
    [2025,275235,10383,.251,29164,75,5713,78,1401,14161,1123],
    [2026,303154,11685,.247,35803,2248,3914,94,1319,20207,1094]
  ].map(([year,sales,ebit,tax,equity,currentDebt,debt,leaseCurrent,leaseLong,cash,st])=>{
    const capital=equity+currentDebt+debt+leaseCurrent+leaseLong-Math.max(0,cash-sales*cashShare)-st;
    return {year,sales,ebit,tax,equity,currentDebt,debt,leaseCurrent,leaseLong,cash,st,capital,nopat:ebit*(1-tax)};
  });
  const [a,b,c]=rows, average=(b.capital+c.capital)/2;
  // Reprice the equity bridge whenever a user changes the operating cash assumption.
  if(target===undefined) target=(964.62*443.266+c.capital-c.equity)/c.nopat;
  // Flat profit after H. Investment at t finances the next increase. NOPAT1 is the normalized starting level.
  function multiple(g) {
    let value=0;
    for(let t=1;t<=years;t++) value+=Math.pow(1+g,t-1)*(1-g/roiic)/Math.pow(1+wacc,t);
    return value+Math.pow((1+g)/(1+wacc),years)/wacc;
  }
  let lo=0,hi=roiic, implied=null;
  if (target>=multiple(lo)-1e-10 && target<=multiple(hi)+1e-10) {
    for(let k=0;k<80;k++){const g=(lo+hi)/2;if(multiple(g)<target)lo=g;else hi=g;}
    implied=(lo+hi)/2;
  }
  return {rows, target, average, roic:c.nopat/average, margin:c.nopat/c.sales, turnover:c.sales/average,
    economicProfit:c.nopat-wacc*average, historicalIncremental:b.capital>a.capital?(c.nopat-b.nopat)/(b.capital-a.capital):null,
    implied, min:multiple(0), max:multiple(roiic), at8:multiple(.08), solved:implied===null?null:multiple(implied)};
}

const m=analyse();
const close=(actual,expected)=>assert(Math.abs(actual-expected)<1e-7,actual+' differs from '+expected);
const base=m.rows[2];
const bridge=964.62*443.266+base.capital-base.equity;
const benchmark=bridge/base.nopat;
close(benchmark,47.724699992783115);
close(analyse({cashShare:0}).target,47.03562005522);
close(analyse({cashShare:1}).target,49.33218191789);
close(analyse({cashShare:1}).implied,.1786915673);
close(analyse({cashShare:0}).implied,.1737183087);
close(analyse({wacc:.07}).implied,.1489364981);
assert.equal(analyse({wacc:.09}).implied,null);
assert.throws(()=>analyse({target:NaN}));
const leaseNOPAT=(11685+2668*.0305)*.753;
close(leaseNOPAT/(27395.89+(2668+2606)/2),.295012555302);
close(analyse({target:(419920.33+2606)/leaseNOPAT}).implied,.1751604835);
close(analyse({target:419920.33/((11685-174)*.753)}).implied,.1768046723);
close(analyse({target:(419920.33+2*964.62)/8798.805}).implied,.1757178152);
close(m.average,27395.89);
close(m.margin*m.turnover,m.roic);
close(m.roic,.32117244594);
close(m.historicalIncremental,.6048258801);
close(m.economicProfit,6607.1338);
close(m.solved,benchmark);
close(m.min,1/.08);
assert.equal(analyse({years:10}).implied,null);
assert.throws(()=>analyse({wacc:.1,roiic:.09}));
assert.throws(()=>analyse({years:0}));
// Independently value the stream of economic profits on each year's investment.
let economicValue=1/.08;
for(let i=1;i<=15;i++){
  const outlay=(m.implied/.20)*(1+m.implied)**(i-1);
  economicValue+=outlay*(.20-.08)/.08/1.08**i;
}
close(economicValue,benchmark);
console.table(m.rows);
console.log({bridge,benchmark,roic:m.roic,roiic:m.historicalIncremental,economicProfit:m.economicProfit});
for(const cashShare of [0,.02,1]){
  const test=analyse({cashShare});
  console.log({cashShare,target:test.target,growth:test.implied,ROIC:test.roic,ROIIC:test.historicalIncremental});
}
for(const years of [10,15,20,25]) for(const roiic of [.20,.30]){
  const result=analyse({years,roiic});
  if(result.implied!==null) close(result.solved,benchmark);
  console.log({years,roiic,requiredGrowth:result.implied,maximum:result.max});
}
