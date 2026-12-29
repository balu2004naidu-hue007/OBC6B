"""Create a power-controller test vector or decode one bench CAN payload."""
from argparse import ArgumentParser
def crc(data):
 z=0
 for b in data:
  z^=b
  for _ in range(8):z=((z<<1)^(7 if z&128 else 0))&255
 return z
def response(counter,reserve,eclipse):
 if not 0<=counter<=65535 or not 0<=reserve<=100:raise ValueError('Invalid power input')
 p=counter.to_bytes(2,'little')+bytes([reserve|(128 if eclipse else 0)])
 return p+bytes([crc(p)])
def decode(p):
 if len(p)!=8 or crc(p):raise ValueError('CAN application integrity check failed')
 return dict(epoch=int.from_bytes(p[:2],'little'),sample=p[2],output=p[3],reason=p[4],rails=p[5]&7,blocked=p[5]>>4,eps_status=p[6])
if __name__=='__main__':
 parser=ArgumentParser(description=__doc__)
 s=parser.add_subparsers(dest='operation',required=True)
 a=s.add_parser('eps');a.add_argument('sequence',type=int);a.add_argument('reserve',type=int);a.add_argument('--eclipse',action='store_true')
 b=s.add_parser('can');b.add_argument('data_hex')
 args=parser.parse_args()
 if args.operation=='eps':print(response(args.sequence,args.reserve,args.eclipse).hex(' '))
 else:print(decode(bytes.fromhex(args.data_hex)))
