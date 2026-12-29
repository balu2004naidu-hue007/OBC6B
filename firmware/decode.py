"""Decode aligned, header-first SPI MOSI bytes. Reject partial or damaged captures."""
import sys,csv
from pathlib import Path
def read(data):
 if not data or len(data)%14:raise ValueError('Missing or partial packet')
 previous=None
 for i in range(0,len(data),14):
  p=data[i:i+14];z=0
  for b in p:
   z^=b
   for _ in range(8):z=((z<<1)^(7 if z&128 else 0))&255
  if z or p[0]!=214:raise ValueError(f'Bad CRC or marker at {i}')
  e=p[1]+256*p[2]
  if previous is not None and e!=(previous+1)%65536:raise ValueError(f'Gap or reset at {i}')
  previous=e
  yield [e,p[3]&127,p[3]>>7,*p[4:]]
if __name__=='__main__':
 rows=list(read(Path(sys.argv[1]).read_bytes()))
 w=csv.writer(sys.stdout)
 w.writerow('epoch reserve_pct eclipse rails changes blocked valid corrected agree proposal output reason crc'.split())
 w.writerows(rows)
