// Historical FY26 examples. Amounts in ₹ crore except the bank funding ratios (₹ billion).
// See the four accompanying studies for primary sources, scope and hypotheses.
// All rate inputs are percentage points. Maruti uses a relative contribution multiple.
function indiaCases({volume=8, valueTarget=10, internationalMargin=0, equityCost=13,
                     unitRatio=0.75}={}) {
  if (![volume,valueTarget,internationalMargin,equityCost,unitRatio].every(Number.isFinite)
      || volume<=-100 || valueTarget<=-100 || unitRatio<0 || equityCost<0)
    throw new RangeError('Invalid scenario');
  const realisation=(v,q)=>100*((1+v/100)/(1+q/100)-1);
  const bps=(start,finish)=>(finish-start)*10000;
  const ap={
    q4:realisation(10.2,12.4),annual:realisation(4.3,8.7),
    required:realisation(valueTarget,volume),
    consolidatedMarginChange:bps(1436.2/8329.6,1786.6/9228.5)
  };
  const base=1333/12112,now=1820/18195;
  const fixedMix=(11716*1902/17114-396*82/1081)/12112;
  const tt={
    q4:bps(base,now),annual:bps(4899/50363,7209/67602),
    domestic:bps(1351/11716,1902/17114),
    within:bps((1351-19)/12112,fixedMix), mix:bps(fixedMix,now),
    rounding:bps(base,(1351-19)/12112),
    counterfactual:100*(1902+1081*internationalMargin/100)/18195,
    requiredMargin:100*(base*18195-1902)/1081
  };
  const profit=74671.29, capital=(765.22+496854.21+1539.34+556816.45)/2;
  const bank={
    close:100*29600/31053,averageManaged:100*29644/28511,
    capital,roe:100*profit/capital,roeNetWorth:200*profit/(488899.89+546325.46),
    residual:profit-equityCost/100*capital,
    totalBuffer:19.7-11.9,netItems:9179.40-9000
  };
  const exportsAdded=447774-332585,domesticAdded=1974939-1901681,added=2422713-2234266;
  const maruti={
    added,exportsAdded,domesticAdded,volumeShare:100*exportsAdded/added,
    incrementalShare:100*exportsAdded*unitRatio/(domesticAdded+exportsAdded*unitRatio),
    halfThreshold:domesticAdded/exportsAdded,
    profitGrowth:100*(144454/142976-1), mix:100*447774/2422713,
    q4Margin:100*44092/500787
  };
  return {ap,tt,bank,maruti};
}

// Regression checks run with Node. The offline desk embeds only the function above.
import assert from 'node:assert/strict';
const {ap,tt,bank,maruti}=indiaCases();
const near=(actual,expected,tolerance=0.005)=>assert.ok(Math.abs(actual-expected)<tolerance,actual+' vs '+expected);
near(ap.q4,-1.96);near(ap.annual,-4.05);near(ap.required,1.85);near(ap.consolidatedMarginChange,211.75);
near(indiaCases({volume:10}).ap.required,0);
near(tt.q4,-100.29);near(tt.annual,93.65);near(tt.domestic,-41.75);
near(tt.within+tt.mix+tt.rounding,tt.q4,1e-8);near(tt.counterfactual,10.45);
near(indiaCases({internationalMargin:tt.requiredMargin}).tt.counterfactual,100*1333/12112);
near(bank.close,95.32);near(bank.averageManaged,103.97);near(bank.roe,14.14);
near(bank.roeNetWorth,14.43);near(bank.residual,6032.90);near(bank.netItems,179.40);
near(indiaCases({equityCost:15}).bank.residual,-4526.85);
assert.equal(maruti.added,maruti.exportsAdded+maruti.domesticAdded);
near(maruti.volumeShare,61.13);near(maruti.incrementalShare,54.11);
near(indiaCases({unitRatio:maruti.halfThreshold}).maruti.incrementalShare,50);
near(indiaCases({unitRatio:1}).maruti.incrementalShare,maruti.volumeShare);
near(maruti.q4Margin,8.80);near(maruti.profitGrowth,1.03);
for(const bad of [{volume:-100},{equityCost:NaN},{unitRatio:-1}])assert.throws(()=>indiaCases(bad),RangeError);
console.log({ap,tt,bank,maruti});
