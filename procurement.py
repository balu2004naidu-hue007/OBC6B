import csv,re,collections
parts={'100n':'Murata GRM188R71H104KA93D','10u/25V':'TDK C3216X7R1E106K160AB','1u/10V':'Samsung CL31B105KBHNNNE','4.7u/10V':'Samsung CL31B475KBHNNNE','47u/10V':'Murata GRM31CR61A476ME15L','22u/25V':'TDK C3225X7R1E226M250AB','15mF/25V polarized':'Rubycon 25USC15000MEFCSN22X45','1A / 32V':'Littelfuse 0467001.NR','ASE 8 MHz 3V3':'Abracon ASE-8.000MHZ-LC-T','SN65HVD230D':'TI SN65HVD230D','TPS2116DRL':'TI TPS2116DRLR','STM32G431CBT6':'ST STM32G431CBT6','TPSM365R6FRDNR':'TI TPSM365R6FRDNR'}
for k,v in zip(['10k','1k','330','120R DNP','4k7','100k','15800 1%','19800 1%','26700 1%'],['10K','1K','330R','120R','4K7','100K','15K8','19K8','26K7']):parts[k]='Yageo RC0603FR-07'+v+'L'
for k,v in zip(['10000','41200','24000','8250'],['10K','41K2','24K','8K25']):parts[k+' 0.1%']='Yageo RT0603BRD07'+v+'L'
parts['19800 1%']='Vishay TNPW060319K8BECN'
groups=collections.defaultdict(list)
for board,file in [('Main','BOM.csv'),('Pack','power/PowerPack.csv')]:
 for ref,val,fp,*other in list(csv.reader(open(file)))[1:]:
  if ref.startswith('J'):
   val='Header 1x'+str(int(re.search('1x(\\d+)',fp)[1]))
   mpn='Samtec TSW-10'+val[-1]+'-07-G-S'
  else:
   if val.startswith('STM'):val=val.split()[0]
   mpn=parts[val]
  groups[board,val,fp,mpn].append(ref)
assert sum(map(len,groups.values()))==201
with open('Procurement.csv','w') as f:
 w=csv.writer(f);w.writerow('Board Requirement Footprint Manufacturer Candidate_MPN Fit_qty References Decision'.split())
 for (b,v,fp,m),refs in sorted(groups.items()):
  w.writerow([b,v,fp,*m.split(),0 if 'DNP' in v else len(refs),' '.join(refs),'DNP' if 'DNP' in v else 'Review before order'])
print('BOM rows',len(groups),'fitted',sum(int(x['Fit_qty']) for x in csv.DictReader(open('Procurement.csv'))))
