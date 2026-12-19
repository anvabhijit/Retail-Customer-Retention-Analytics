/* Execute the offline dashboard JS with a minimal DOM stub (no dependencies).
   This validates calculation/filter behavior, not browser rendering or accessibility. */
const fs=require("fs"),path=require("path"),vm=require("vm"),assert=require("assert");
const root=path.resolve(__dirname,".."),html=fs.readFileSync(path.join(root,"dashboard/index.html"),"utf8");
const payload=html.match(/<script id="demo-data" type="application\/json">([\s\S]*?)<\/script>/)[1];
const code=html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1];
const elements=new Map();
const element=id=>{
 if(!elements.has(id))elements.set(id,{value:"",innerHTML:"",textContent:id==="demo-data"?payload:"",events:{},addEventListener(k,fn){this.events[k]=fn}});
 return elements.get(id);
};
const context=vm.createContext({document:{getElementById:element},console});
vm.runInContext(code,context);
function calc(filters){return vm.runInContext(`(()=>{const {cs,tx}=selection(${JSON.stringify(filters)});return metric(cs,tx)})()`,context)}
const expected=JSON.parse(fs.readFileSync(path.join(root,"data/processed/summary.json"),"utf8"));
function close(a,b){assert(Math.abs(a-b)<1e-8,`${a} != ${b}`)}
function check(m,ref){assert.equal(m.customers,ref.Customers);assert.equal(m.known,ref.Labelled_Customers);assert.equal(m.inactive,ref.Inactive_Customers);assert.equal(m.repeat,ref.Repeat_Customers);close(m.churn,ref.Churn_Rate);close(m.repeatRate,ref.Repeat_Rate);close(m.meanProxy,ref.Mean_Membership_Spend_Proxy);close(m.promoShare,ref.Promotion_Rate);close(m.redemption,ref.Redemption_Rate)}
check(calc({}),expected.overall);
for(const key of ["Region","Preferred_Channel","Income_Level","Loyalty_Tier"]){
 for(const row of expected[key])check(calc({[key]:row[key]}),row);
}
assert(element("kpis").innerHTML.includes("23.61%"));
element("Loyalty_Tier").value="Basic";element("Loyalty_Tier").events.change();
assert(element("kpis").innerHTML.includes("36.84%"));
assert(element("kpis").innerHTML.includes("98"));
element("Region").value="North";element("Region").events.change();
assert(calc({Loyalty_Tier:"Basic",Region:"North"}).customers<98);
element("reset").events.click();assert(element("kpis").innerHTML.includes("23.61%"));
assert.equal(calc({Region:"Not a region"}).customers,0);assert.equal(calc({Region:"Not a region"}).churn,null);
console.log("Dashboard JS: overall KPIs, all four filter dimensions, combined filters, reset, empty cohort, and render calls passed.");
