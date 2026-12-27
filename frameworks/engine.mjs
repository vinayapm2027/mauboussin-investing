// Project conventions. Inputs are decimals (0.10 = 10%) and consistent monetary units.
// A route identifies permissible work. Evidence still determines every conclusion.
const routeOptions = {
  business: {operator:'Operating company', customer:'Customer or subscription business', lender:'Bank or other lender', mixed:'Mixed group', insurer:'Insurer'},
  data: {complete:'Matched accounts and claims', partial:'Incomplete financial statements', units:'Operating metrics only'},
  price: {missing:'No usable price', dated:'Dated price or transaction'},
  question: {business:'Business economics', growth:'Growth and advantage', capital:'Capital allocation', price:'What does the price require?'}
};
// Additional evidence gates. A complete set of accounts alone never passes these tests.
const evidenceOptions={
  profitTest:{unknown:'Profit base unverified',positive:'Positive normalised NOPAT verified',nonpositive:'Loss or break-even'},
  unitTest:{unchecked:'Units or claims unverified',operating:'All operating units and claims reconciled',
    lender:'Includes a lender with reconciled common equity and all claims matched',
    specialist:'Includes an insurer or a material unit without a suitable valuation'}
};
function analysisPlan({business,data,price,question,profitTest='unknown',unitTest='unchecked'}) {
  const inputs={business,data,price,question};
  for (const [key,choices] of Object.entries(routeOptions))
    if (!Object.hasOwn(choices, inputs[key])) throw new RangeError('Choose a valid '+key);
  for(const [key,choice] of Object.entries({profitTest,unitTest}))
    if(!Object.hasOwn(evidenceOptions[key],choice))throw new RangeError('Check '+key);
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
      const ready=unitTest==='lender'||unitTest==='operating';
      if(unitTest==='lender')add(17);
      if(!ready)limits.push('Stop group valuation. List each unit, ownership percentage, applicable model, outside claim and any missing evidence.');
      if(unitTest==='specialist')limits.push('Require a separate specialist assessment. Never enter a missing value as zero.');
      mode=complete&&valued&&ready?'parts':'segment';
      output=mode==='parts'?'Value units separately and reconcile claims to parent equity.':'Build a segment and ownership bridge. Identify any unvalued unit.';
      limits.push('Run a separate route for each material unit. Count outside ownership once. Withhold a group total while any material unit, ownership claim, parent cost or elimination is missing.');
    }else if(business==='lender'){
      add(17);
      mode=complete&&valued?'residual':complete?'equity':'funding';
      output=mode==='residual'?'Reverse-test equity expectations using opening book and residual income.':
        mode==='equity'?'Test historical ROE, credit costs and equity requirements.':'Reconcile loan, funding and capital definitions. Request opening and closing common equity, attributable profit and all changes in book value.';
      limits.push('Withhold residual income until the common equity roll-forward reconciles. Keep interest in operations. Omit industrial EV, WACC and ROIC. Match each risk ratio to its own requirement.');
    }else{
      if(data!=='units')add(1);
      if(business==='customer')add(7);
      if(complete)add(2);
      if(question==='growth'||!complete)add(6,5);
      if(complete){
        add(3,4,5);
        if(question==='capital')add(8,9);
        add(10);
        const canSolve=valued&&profitTest==='positive';
        if(canSolve)add(11);
        mode=canSolve?'reverse':'operations';
        if(valued&&!canSolve)limits.push('Stop reverse DCF. Reconcile normalised profit, unit economics, cash runway and funding needs first.');
        output=canSolve?'Solve for one price-implied driver. Reprice and stress the solution.':'Estimate returns and solve for an operating threshold.';
        limits.push('Use a normalised positive profit base and matched claims before reverse DCF. Withheld ratios stay blank.');
      }else{
        if(data==='partial')add(3);
        mode=business==='customer'?'cohort':'threshold';
        output=mode==='cohort'?'Describe retention and revenue. Test survival only with matched customer cohorts.':'Compute a unit, capacity or margin threshold with available evidence.';
        if(mode==='cohort')limits.push('Withhold payback and customer value until acquisition cost, survival and cash contribution are documented. Revenue retention alone cannot identify customer churn.');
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
    const priced=['parts','residual','reverse'].includes(mode);
    if(question!=='price'||priced)limits.push(focus[business]||focus.default);
    if(question==='price'&&!priced)limits.push('A price conclusion is blocked. List the specific missing inputs before solving.');
    if(question==='capital'&&!complete)limits.push('Compare the evidence required for each use of funds. Withhold the ranking pending cost and funding data.');
    add(12,13);
    if(priced)add(14);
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
  // Project screen for cancellation and very small denominators, independent of currency units.
  const floor=Math.max(uncertainty,1e-6*Math.max(sales,Math.abs(opening),Math.abs(closing)));
  const average=opening/2+closing/2,stable=opening>0&&closing>0&&average>floor;
  const warning=stable?null:'Review zero, negative or immaterial capital before using returns';
  let lagged=null;
  if(previousProfit!=null&&earliest!=null){
    finite(previousProfit,earliest);
    const change=opening-earliest;
    if(earliest>0&&opening>0&&change>Math.max(uncertainty,1e-6*Math.max(opening,earliest)))lagged=(profit-previousProfit)/change;
  }
  return {average,floor,warning,margin:profit/sales,turnover:stable?sales/average:null,
    roic:stable?profit/average:null,economicProfit:stable?profit-rate*average:null,lagged};
}
function bridge({price,shares,debt,preferred,minorities,minorityBasis,other,cash,stakes}){
  finite(price,shares,debt,preferred,minorities,other,cash,stakes);
  requireCondition(price>0&&shares>0&&Math.min(debt,preferred,other,cash,stakes)>=0,'Review equity and claim signs');
  if(minorities!==0)requireCondition(minorityBasis==='market'||minorityBasis==='book-proxy','Declare the minority valuation basis');
  requireCondition(minorities>=0||minorityBasis==='book-proxy','A signed book proxy is not a market value');
  const adjustment=debt+preferred+minorities+other-cash-stakes;
  return {enterprise:price*shares+adjustment,adjustment,minorityBasis:minorities===0?'none':minorityBasis,
    warning:minorityBasis==='book-proxy'?'Reprice outside ownership before interpreting market value':null};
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
  // Compare with the nearby endpoint only. On long horizons the far
  // endpoint can be trillions of times larger than a legitimate target.
  const flat=profit/rate,full=value(incremental).total;
  finite(flat,full);
  requireCondition(flat>0&&full>0,'Rescale inputs before comparing endpoints');
  const range={low:Math.min(flat,full),high:Math.max(flat,full)};
  const near=(x,y,tolerance=1e-12)=>Math.abs(x-y)<=tolerance*Math.max(x,y);
  const atFlat=near(enterprise,flat),atFull=near(enterprise,full);
  if(!atFlat&&!atFull&&(enterprise<range.low||enterprise>range.high))
    return {...range,status:'out-of-range',growth:null};
  if(near(flat,full,1e-10))return {...range,status:'indeterminate',growth:null};
  let a=0,b=incremental;
  for(let i=0;!atFlat&&!atFull&&i<90;i++){
    const g=a+(b-a)/2;
    if(g===a||g===b)break;
    if((value(g).total<enterprise)===(full>flat))a=g;else b=g;
  }
  const error=g=>Math.abs(value(g).total-enterprise);
  const growth=atFlat?0:atFull?incremental:error(a)<=error(b)?a:b;
  const {total,tail}=value(growth);
  if(!near(total,enterprise,1e-10))
    return {...range,status:'precision-limit',growth:null};
  const scale=(1+growth)**years;
  finite(scale);
  return {...range,status:'solved',growth,reinvestment:growth/incremental,
    repriced:total,terminalShare:tail/total,scale};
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
  for(const {profit,dividend,netIssue,minimumBook,reportedClosing} of years){
    finite(profit,dividend,netIssue);
    requireCondition(dividend>=0,'Invalid dividend');
    const residual=profit-rate*book;
    discount/=1+rate;pv+=residual*discount;
    const closing=book+profit-dividend+netIssue;
    requireCondition(closing>0,'Rebuild the recapitalisation and loss path');
    if(minimumBook!==undefined){
      finite(minimumBook);
      requireCondition(minimumBook>=0&&closing>=minimumBook,'Distribution breaches supplied common equity floor');
    }
    if(reportedClosing!==undefined){
      finite(reportedClosing);
      requireCondition(Math.abs(closing-reportedClosing)<=1e-9*Math.abs(closing),'Reconcile other equity movements first');
    }
    schedule.push({book,residual,closing});book=closing;
  }
  return {schedule,equity:opening+pv+discount*tailPVAtEnd};
}
export {routeOptions,evidenceOptions,analysisPlan,measureReturns,bridge,reverseDCF,updateProbability,scenarioValue,residualIncome};
