from pathlib import Path
import subprocess,csv,re
def run(name,s,keys):
 Path(name+'.cir').write_text('FN IR R12 '+name+'\n'+s+'\n.end\n')
 subprocess.run(['ngspice','-b','-o',name+'.log',name+'.cir'],check=True,stdout=subprocess.DEVNULL)
 log=Path(name+'.log').read_text()
 return [float(re.search(r'^'+k+r'\s+=\s+([-+0-9.eE]+)',log,re.M)[1]) for k in keys]
with open('alimentacion.csv','w') as f:
 w=csv.writer(f);w.writerow('Fuente,Ventrada,Ipico_A,Vsys_min,V3_min,Ientrada_max_A,P_U2_W'.split(','))
 for mode,V in [('USB',5.25),('USB',5),('USB',4.75)]+[('BAT',v) for v in [4.2,3.7,3.6,3.5,3.4,3.3,3.2]]:
  for I in [.10,.135,.20]:
   s=f'Vin src 0 {V}\n'
   if mode=='USB':
    s+='''Rext src f 0.25
Rin f bus 0.025
C1 bus 0 10u
Ichg bus 0 0.259
Vdiode bus d 0.32
Rprot d sys 0.105
Bheat heat 0 V=0.259*(v(bus)-3.2)
'''
   else:s+='''Rcell src b 0.15
Rpath b sys 0.16
Vheat heat 0 0
'''
   s+=f'''Csys sys 0 20u
Baux sys 0 I=0.05/(0.8*max(2,v(sys)))
Vtest sys sense 0
Breg sense out I=min(0.5,max(0,min((3.3-v(out))/0.05,(v(sense)-v(out))/1.0)))
Cout out 0 15u
Iload out 0 pulse(0.03 {I} 1m 2u 2u 3m 8m)
.tran 2u 6m
.meas tran sysmin min v(sys)
.meas tran outmin min v(out)
.meas tran srcmin min i(Vin)
.meas tran heatmax max v(heat)
'''
   a,b,c,d=run(f'{mode}_{V}_{I}',s,['sysmin','outmin','srcmin','heatmax'])
   w.writerow([mode,V,I,a,b,-c,d])
with open('bus.csv','w') as f:
 w=csv.writer(f);w.writerow(['pF','t30_70_ns','Vlow'])
 for cap in [30,60,100,200,300,400]:
  t,v=run('SDA_'+str(cap),f'''Vcc p 0 4.964
Rpull p s 3300
Cline s 0 {cap}p
Vgate g 0 pulse(1 0 5u 1n 1n 5u 10u)
S1 s 0 g 0 sw
.model sw sw(Ron=50 Roff=1e10 Vt=0.5)
.tran 1n 12u
.meas tran rise trig v(s) val=1.4892 rise=1 targ v(s) val=3.4748 rise=1
.meas tran low find v(s) at=4.9u''',['rise','low'])
  w.writerow([cap,round(t*1e9,1),v])
