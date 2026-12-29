import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--disable-software-rasterizer'])
 for width in [360,1280]:
  page=b.new_page(viewport={'width':width,'height':960})
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto((Path(__file__).resolve().parents[1]/'OBC6B-Lab.html').as_uri())
  for i in range(8):
   page.select_option('#scenario',index=i)
   for j in range(16):
    page.locator('#strip button').nth(j).click()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    if i==6 and j==7:assert 'MISSED' in page.inner_text('#verdict')
    if i==2 and j==3:assert 'VETO' in page.inner_text('#verdict')
  page.locator('summary').nth(1).click()
  for i in range(16):
   page.select_option('#packet',index=i)
   assert 'CRC OK' in page.inner_text('#decoded')
   page.click('#flip')
   assert 'REJECTED' in page.inner_text('#decoded')
  print("PASS",width,"px, 128 mission states and all SPI bit-toggle scenarios")
  for i in range(6):
   page.select_option('#fault',index=i)
   for j in range(12):
    page.locator('#steps button').nth(j).click()
    assert page.locator('#cells .cell').count()==4
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   if i==4:assert 'Inhibited' in page.inner_text('#cells')
   if i==5:
    page.locator('#steps button').nth(4).click()
    assert 'Wrong' in page.inner_text('#cells')
  for v in ['5','3.3','1.8']:
   page.select_option('#rail',v)
   for c in ['10','22','56','bank']:
    page.select_option('#cap',c)
    for d in ['1','5','10','20']:
     page.select_option('#delay',d)
     assert float(page.inner_text('#low').split()[0])<=float(v)
  for i in range(16):
   page.locator('#cursor').fill(str(i))
   assert page.inner_text('#busstep')==f'STEP {i:02d} / 15'
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   if i==14:assert 'Bus off' in page.inner_text('#buscards')
   if i==3:assert 'Stale' in page.inner_text('#buscards')
  page.click('#earlier');page.click('#later')
  assert page.is_disabled('#later')
  print('PASS',width,'px, 16 bus states and navigation')
  for src in ["96","100"]:
   page.select_option("#level",src)
   assert ("BELOW" if src=="96" else "WITHIN") in page.inner_text("#sourceResult")
  for cut in range(26):
   page.fill("#cut",str(cut))
   assert ("record 3" if cut==25 else "record 2") in page.inner_text("#recover")
  page.click("#journalFlip");assert "record 2" in page.inner_text("#recover")
  assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
  print("PASS supply and recorder controls",width)
  assert "10.06" in page.inner_text("#infoG")
  page.select_option("#bitsG",index=1)
  assert "Reason 7" in page.inner_text("#meaningG")
  assert page.evaluate("""()=>{let n=0;for(let i=0;i<144;i++){let v=i;for(let k of ["newrail","beforeG","afterG","retG","gapG"]){let e=document.getElementById(k);e.selectedIndex=v%e.length;v=Math.floor(v/e.length)}document.getElementById("gapG").onchange();if(!document.getElementById("trialG").textContent.includes("NaN"))n++}return n}""")==144
  assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
  print("PASS",width,"px, 144 regulated transfers and protected memory replay")
  assert not errors,errors
  print('PASS',width,'px, 72 replay states, 48 transfer plots')
 b.close()
