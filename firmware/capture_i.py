from emulate import execute,Path,N
wave,_,_=execute('supervisor')
frames=[execute('lane',wave,lane=i) for i in range(3)]
_,log,data=execute('supervisor',rx=frames)
assert len(data)==N and all(p[0]==215 and p[7]==(3 if i<3 else 7) and p[8]==(5 if i<3 else 21)*p[10] for i,p in enumerate(data))
Path('../system/arm.bin').write_bytes(b''.join(data))
print('PASS',N,'ARM epochs, three compiled lanes and supervisor SPI')
