const fs=require('fs'),assert=require('assert'),vm=require('vm')
const src=fs.readFileSync(__dirname+'/../OBC6B-Lab.html','utf8').split('<script>')[1].split('</script>')[0]
const elements={rail:{value:'3.3'},delay:{value:'10'},cap:{value:'22'},fault:{selectedIndex:1}}
const document={getElementById:id=>elements[id]??={style:{}}}
const ctx=vm.createContext({document,clearInterval, setInterval})
vm.runInContext(src,ctx)
for(let i=0;i<6;i++){
 elements.fault.selectedIndex=i;elements.fault.onchange()
 for(let j=0;j<12;j++){
  vm.runInContext('n='+j+';draw()',ctx)
  const s=elements.cells.innerHTML
  assert.equal(s.match(/class="cell"/g).length,4)
  assert.equal(s.includes('Inhibited'),i===4&&j>=2)
  assert.equal(s.includes('Wrong'),i===5&&j>=2&&j<=4)
 }
}
let failed=0
for(const line of fs.readFileSync(__dirname+'/transients.csv','utf8').trim().split(/\r?\n/).slice(1)){
 const [v,c,d,lo,ok]=line.split(',')
 elements.rail.value=v;elements.cap.value=c;elements.delay.value=d;elements.delay.onchange()
 assert(Math.abs(parseFloat(elements.low.textContent)-Number(lo))<0.0001)
 assert.equal(elements.result.textContent.includes('WITHIN'),ok=='1')
 assert(!elements.graph.innerHTML.includes('NaN'));failed+=1-Number(ok)
}
console.log('PASS Node DOM stub, 72 replay states and 36 traces agree with CSV. Below 95% in '+failed+' cases.')
let seen=0
for(const row of fs.readFileSync(__dirname+'/banks.csv','utf8').trim().split(/\r?\n/).slice(1)){
 const [rail,,src,ratio,,delay,min]=row.split(',')
 if(Number(src)!==.98||Number(ratio)!==.5)continue
 elements.rail.value=({'3V3':'3.3','1V8':'1.8','5V':'5'})[rail]
 elements.cap.value='bank';elements.delay.value=delay;elements.delay.onchange()
 assert(Math.abs(parseFloat(elements.low.textContent)-Number(min))<.0001)
 seen++
}
assert.equal(seen,12);console.log('PASS 12 Rev C plot minima versus banks.csv')
