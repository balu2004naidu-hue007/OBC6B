from peripheral import *
bus=Peripheral()
wave,_,_=execute('bus_io',bus=bus)
frames=[execute('lane',wave,lane=i) for i in range(3)]
bus=Peripheral()
wave2,events,spi=execute('bus_io',rx=frames,bus=bus)
assert wave==wave2 and len(bus.status)==16
rows=[]
for i,e in enumerate(events):
 eps,can=bus.status[i]
 assert eps=={3:5,6:4,7:1,8:3,9:2,10:6,11:5}.get(i,0),(i,eps)
 assert can=={5:2,12:4,13:5,14:3}.get(i,0),(i,can)
 assert e[10]==(127 if eps else 81)
 assert e[11]==(3 if i in (1,2,13,14,15) else 0),(i,e)
 assert e[9] and crc(spi[i])==0
 if i in bus.sent:
  p=bytes.fromhex(bus.sent[i])
  assert list(p[:7])==[i,0,e[10],e[11],e[12],e[2]|e[4]<<4,eps]
 rows.append([i,faults[i],eps,can,e[10],e[11],e[12],bus.sent.get(i,'')])
assert bus.cancel==[13] and len(bus.sent)==14
clockoff=Peripheral(False)
_,silent,_=execute('bus_io',bus=clockoff)
assert len(clockoff.status)==16 and all(c==1 for _,c in clockoff.status) and not clockoff.sent
assert all(e[11]==0 for e in silent)
with open('../checks/bus.csv','w') as f:
 w=csv.writer(f);w.writerow('step stimulus eps_status can_status sample output reason can_request_hex'.split());w.writerows(rows)
Path('../checks/bus.json').write_text(json.dumps(rows))
print('PASS 16 epochs, compiled bus voter plus three lane images. Counter wrap, duplicate, backwards, CRC, NACK, busy, line and range.')
print('PASS CAN request layout, three FIFO slots, full, cancellation, timeout, bus-off and missing HSE with silent lanes.')
