// Project conventions. Inputs are decimals (0.10 = 10%) and consistent monetary units.
// A route identifies permissible work. Evidence still determines every conclusion.
const routeOptions = {
  business: {operator:'Operating company', customer:'Customer or subscription business', lender:'Bank or other lender', mixed:'Mixed group', insurer:'Insurer'},
  data: {complete:'Matched accounts and claims', partial:'Incomplete financial statements', units:'Operating metrics only'},
  price: {missing:'No usable price', dated:'Dated price or transaction'},
  question: {business:'Business economics', growth:'Growth and advantage', capital:'Capital allocation', price:'What does the price require?'}
};
function analysisPlan({business,data,price,question}) {
  const inputs={business,data,price,question};
  for (const [key,choices] of Object.entries(routeOptions))
    if (!Object.hasOwn(choices, inputs[key])) throw new RangeError('Choose a valid '+key);
  const valued=price==='dated', complete=data==='complete';
  const ids=[],limits=[],add=(...ns)=>ns.forEach(n=>{
    const id='F'+String(n).padStart(2,'0');
    if(!ids.includes(id))ids.push(id);
  });
  let output,mode;
  if(business==='insurer'){
    mode='specialist';
    output='Request underwriting results, reserve development, investment risk and applicable solvency evidence.';
    limits.push('Stop valuation. A bank model cannot substitute for an insurance model.');
    add(16,13,15);
  }else{
    if(business==='mixed'){
      add(18);
      mode=complete&&valued?'parts':'segment';
      output=mode==='parts'?'Value units separately and reconcile claims to parent equity.':'Build a segment and ownership bridge. Identify any unvalued unit.';
      limits.push('Run a separate route for each material unit. Withhold a group total while a material unit or elimination is missing.');
    }else if(business==='lender'){
      add(17);
      mode=complete&&valued?'residual':complete?'equity':'funding';
      output=mode==='residual'?'Reverse-test equity expectations using opening book and residual income.':
        mode==='equity'?'Test historical ROE, credit costs and equity requirements.':'Reconcile loan, funding and capital definitions. Request matching equity and profit.';
      limits.push('Keep interest in operations. Omit industrial EV, WACC and ROIC. Match each risk ratio to its own requirement.');
    }else{
      if(data!=='units')add(1);
      if(business==='customer')add(7);
      if(complete)add(2);
      if(question==='growth'||!complete)add(6,5);
      if(complete){
        add(3,4,5);
        if(question==='capital')add(8,9);
        add(10);
        if(valued)add(11);
        mode=valued?'reverse':'operations';
        output=valued?'Solve for one price-implied driver. Reprice and stress the solution.':'Estimate returns and solve for an operating threshold.';
        limits.push('Use a normalised positive profit base and matched claims before reverse DCF. Withheld ratios stay blank.');
      }else{
        mode=business==='customer'?'cohort':'threshold';
        output=mode==='cohort'?'Test cohort survival and acquisition payback. Identify the missing costs.':'Compute a unit, capacity or margin threshold with available evidence.';
        limits.push('Withhold unsupported ROIC, incremental returns, free cash flow and valuation. A quote cannot fill missing accounts.');
      }
    }
    if(!valued)limits.push('No priced-in claim. Report an operating hurdle, even if valuation was requested.');
    if(!complete&&['mixed','lender'].includes(business))limits.push('Incomplete statements block a defensible equity value and any unsupported return measure.');
    if(question==='capital'&&complete&&business==='lender')add(9);
    if(complete&&question==='business'&&['operator','customer'].includes(business))add(6);
    const focus={
      business:{lender:'Separate funding cost, credit costs and the return on common equity.',mixed:'Locate the source of group profit and every claim on it.',default:'Explain the margin and capital required to serve one more customer.'},
      growth:{lender:'Estimate how much retained equity the next credit vintage needs.',mixed:'Separate true segment growth from acquisition and mix effects.',default:'Translate forecast growth into units, share, capital and a capacity deadline.'},
      capital:{lender:'Stress credit losses and required buffers before evaluating a distribution.',mixed:'Compare alternative uses of parent cash after holding-company commitments.',default:'Compare the best alternative project with a payout, allowing for lost liquidity.'},
      price:{lender:'Keep the required equity return separate from the cost of deposits.',mixed:'Identify which segment bears the unexplained part of the price.',default:'Change one driver at a time and test whether another combination fits.'}
    }[question];
    if(question!=='price'||(complete&&valued))limits.push(focus[business]||focus.default);
    if(question==='price'&&(!complete||!valued))limits.push('A price conclusion is blocked. List the specific missing inputs before solving.');
    if(question==='capital'&&!complete)limits.push('Compare the evidence required for each use of funds. Withhold the ranking pending cost and funding data.');
    add(12,13);
    if(valued&&complete)add(14);
    add(16,15);
  }
  return {mode,output,limits,ids};
}
function finite(...ns){
  if(!ns.every(Number.isFinite))throw new TypeError('Supply finite numerical inputs');
}
function requireCondition(ok,msg){if(!ok)throw new RangeError(msg);}
function measureReturns({profit,sales,opening,closing,rate,previousProfit,earliest,uncertainty=0}){
  finite(profit,sales,opening,closing,rate,uncertainty);
  requireCondition(rate>=0&&sales>0&&uncertainty>=0,'Review sales, rate and uncertainty');
  const average=(opening+closing)/2,stable=average>uncertainty;
  let lagged=null;
  if(previousProfit!=null&&earliest!=null){
    finite(previousProfit,earliest);
    const change=opening-earliest;
    if(change>uncertainty)lagged=(profit-previousProfit)/change;
  }
  return {average,margin:profit/sales,turnover:stable?sales/average:null,
    roic:stable?profit/average:null,economicProfit:stable?profit-rate*average:null,lagged};
}
function bridge({price,shares,debt,preferred,minorities,other,cash,stakes}){
  finite(price,shares,debt,preferred,minorities,other,cash,stakes);
  requireCondition(price>0&&shares>0&&Math.min(debt,preferred,other,cash,stakes)>=0,'Review equity and claim signs');
  // Minorities may be negative in a disclosed book-value proxy. Explain the treatment.
  const adjustment=debt+preferred+minorities+other-cash-stakes;
  return {enterprise:price*shares+adjustment,adjustment};
}
function reverseDCF({profit,enterprise,rate,incremental,years}){
  finite(profit,enterprise,rate,incremental,years);
  requireCondition(profit>0&&enterprise>0&&rate>0&&incremental>0&&Number.isInteger(years)&&years>0&&years<=100,'Require positive amounts, returns and 1–100 whole investment years');
  // Annual investments earn from the following period. No growth after H.
  function value(g){
    let n=profit,pv=0,discount=1;
    for(let i=0;i<years;i++){
      discount/=1+rate;
      pv+=discount*n*(1-g/incremental);
      n*=1+g;
    }
    const tail=n*discount/rate,total=pv+tail;
    finite(tail,total);
    return {total,tail};
  }
  const flat=value(0).total,full=value(incremental).total;
  const range={low:Math.min(flat,full),high:Math.max(flat,full)};
  const eps=1e-10*Math.max(flat,full,enterprise);
  if(enterprise<range.low-eps||enterprise>range.high+eps)
    return {...range,status:'out-of-range',growth:null};
  if(Math.abs(flat-full)<eps)return {...range,status:'indeterminate',growth:null};
  let a=0,b=incremental;
  for(let i=0;i<90;i++){
    const g=(a+b)/2;
    if((value(g).total<enterprise)===(full>flat))a=g;else b=g;
  }
  const growth=(a+b)/2,{total,tail}=value(growth);
  return {...range,status:'solved',growth,reinvestment:growth/incremental,
    repriced:total,terminalShare:tail/total,scale:(1+growth)**years};
}
function updateProbability(prior,signalIfTrue,signalIfFalse){
  finite(prior,signalIfTrue,signalIfFalse);
  requireCondition([prior,signalIfTrue,signalIfFalse].every(n=>n>=0&&n<=1),'Invalid probability');
  const joint=prior*signalIfTrue,signal=joint+(1-prior)*signalIfFalse;
  return signal===0?null:joint/signal;
}
function scenarioValue(states){
  requireCondition(Array.isArray(states)&&states.length>0,'Supply at least one state');
  let total=0,sum=0;
  for(const {weight,value} of states){
    finite(weight,value);requireCondition(weight>=0&&weight<=1,'Invalid state weight');
    total+=weight;sum+=weight*value;
  }
  requireCondition(Math.abs(total-1)<1e-9,'Scenario weights must sum to one');
  return sum;
}
function residualIncome({opening,rate,years,tailPVAtEnd}){
  finite(opening,rate,tailPVAtEnd);
  requireCondition(opening>0&&rate>0&&Array.isArray(years)&&years.length>0,'Review opening book, equity charge or periods');
  let book=opening,pv=0,discount=1;
  const schedule=[];
  for(const {profit,dividend,netIssue} of years){
    finite(profit,dividend,netIssue);
    requireCondition(dividend>=0,'Invalid dividend');
    const residual=profit-rate*book;
    discount/=1+rate;pv+=residual*discount;
    const closing=book+profit-dividend+netIssue;
    requireCondition(closing>0,'Rebuild the recapitalisation and loss path');
    schedule.push({book,residual,closing});book=closing;
  }
  return {schedule,equity:opening+pv+discount*tailPVAtEnd};
}
export {routeOptions,analysisPlan,measureReturns,bridge,reverseDCF,updateProbability,scenarioValue,residualIncome};
