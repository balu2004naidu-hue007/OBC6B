(()=>{
const q=id=>document.getElementById(id),profiles=PROFILE_DATA
function show(){
 const [v,i,n,r]=profiles[q('supply').value],f=+q('level').value/100,c=47*n*q('ret').value/100
 const loss=i*(.17+r+q('gap').value/c),lo=v*f-loss,m=(lo-.95*v)*1000
 q('marginCards').innerHTML=[['BANK',c.toFixed(1)+' µF'],['LOAD',lo.toFixed(3)+' V'],['FLOOR',(.95*v).toFixed(3)+' V'],['MARGIN',m.toFixed(1)+' mV']].map(([k,x])=>'<div class="cell"><small>'+k+'</small><h3>'+x+'</h3></div>').join('')
 q('sourceResult').textContent=(m<0?'BELOW':'WITHIN')+' the 95% screen. Minimum modeled source for this case is '+(95+100*loss/v).toFixed(2)+'% of nominal.'
}
for(const id of ['supply','level','ret','gap'])q(id).onchange=show
let bad=false
function cut(){
 const x=+q('cut').value
 q('saved').textContent=x+' / 25 bytes written. '+(x===25?'Slot A committed.':x===0?'Both old slots intact.':'Slot A invalid until the last byte.')
 q('journalFlip').textContent=bad?'Undo corruption':'Corrupt the newest valid record'
 q('recover').textContent=(bad&&x>0&&x<25?'No valid record remains.': 'Recovered record '+((x===25?3:2)-Number(bad))+'.')+' Output starts in hold.'
}
q('cut').oninput=()=>{bad=false;cut()};q('journalFlip').onclick=()=>{bad=!bad;cut()};show();cut()
})()
;(()=>{
const data=TRIALS_G,results=GUARD_G,g=id=>document.getElementById(id)
const cards=xs=>xs.map(([key,val])=>'<div class="cell"><small>'+key+'</small><h3>'+val+'</h3></div>').join('')
function update(){
 const key=g('newrail').value
 const group=data.filter(r=>r[0]===key)
 const a=group[g('beforeG').selectedIndex?47:0][1],b=group[g('afterG').selectedIndex?47:0][1]
 const r=group.find(r=>r[1]===a&&r[2]===b&&r[3]*100==g('retG').value&&r[4]==g('gapG').value)
 g('trialG').innerHTML=cards([['FROM',a.toFixed(3)+' V'],['TO',b.toFixed(3)+' V'],['LOWEST',r[5].toFixed(4)+' V'],['HIGHEST',r[6].toFixed(4)+' V']])
 g('infoG').textContent='Lower margin '+r[7].toFixed(2)+' mV · Upper margin '+r[8].toFixed(2)+' mV'
 const k=g('bitsG').selectedIndex
 g('guardG').innerHTML=cards(results[k].map((x,i)=>['STEP 0'+i,['Hold','Housekeeping','Sample','High rate'][x]]))
 g('meaningG').textContent=k?'Uncorrectable error. Reason 7 locks the output in hold until reset.':'One corrupted bit was corrected in memory. Normal decisions continued.'
}
for(const id of ['newrail','beforeG','afterG','retG','gapG','bitsG'])g(id).onchange=update
update()
})()
