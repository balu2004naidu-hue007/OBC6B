"""Check a measured, synchronized capture after startup or through a transfer.
Rows with ready=0 still undergo power checks. This cannot detect peaks between samples.
"""
import csv,math,sys
def verify(rows):
 prev=None;peak=0;bad=[];n=ready=0
 for n,r in enumerate(rows,1):
  t,vin,i,v5,v33,v18=[float(r[k]) for k in 'time_s vin_V current_A rail5_V rail33_V rail18_V'.split()]
  assert all(math.isfinite(x) for x in [t,vin,i,v5,v33,v18])
  assert prev is None or t>prev
  prev=t
  assert r['ready'] in ['0','1']
  peak=max(peak,vin*i)
  if not 6<=vin<=12 or i<0 or vin*i>5:bad.append((n,'input'))
  if r['ready']=='1':
   ready+=1
   if any(not .95*target<=value<=1.05*target for target,value in zip((5,3.3,1.8),(v5,v33,v18))):bad.append((n,'rail'))
 if not ready:raise ValueError('No operating samples')
 return n,peak,bad
if __name__=='__main__':
 if sys.argv[1]=='--self-test':
  def row(t,a,v):
   return dict(time_s=t,vin_V=10,current_A=a,rail5_V=5,rail33_V=v,rail18_V=1.8,ready='1')
  assert verify([row(0,.4,3.3),row(1,.51,3.3),row(2,.5,3.1)])[2]==[(2,'input'),(3,'rail')]
  print('PASS synthetic boundary checks. No physical measurement.')
 else:
  with open(sys.argv[1]) as f:n,p,b=verify(csv.DictReader(f))
  print('Samples',n,'peak W',p,'violations',len(b),'first five',b[:5])
  sys.exit(bool(b))
