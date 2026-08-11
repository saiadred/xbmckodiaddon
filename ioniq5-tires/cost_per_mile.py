# 2022 Ioniq 5 SEL AWD - 235/55R19 cost/mile + performance-weighted ranking
KWH=0.34; ELEC=0.1844; INSTALL=140.0; LF=0.75
PERF_RATE=0.15   # cents/mile of cost you are willing to pay per point of grip score
base=KWH*ELEC
# name, $/tire, rebate/set, warranty, energy penalty %, perf score 0-10 (wet-weighted)
T=[
 ("Continental TrueContact Tour 54",210.23,110,80000,3.0,6.8),
 ("Bridgestone Alenza AS Ultra",    258.78, 80,80000,4.0,7.3),
 ("Michelin Defender2",             254.99, 70,80000,5.0,6.5),
 ("Continental CrossContact LX25",  224.99,110,70000,3.0,7.0),
 ("Firestone Destination LE3",      158.70,  0,70000,4.0,6.0),
 ("Pirelli Scorpion AS Plus 3",     244.35,  0,70000,3.0,7.5),
 ("Hankook Weatherflex GT",         238.00, 80,70000,6.0,7.2),
 ("Kumho Crugen HP71 / HP71 EV",    193.90,  0,65000,0.5,6.2),
 ("Toyo Open Country Q/T",          265.17,  0,65000,3.0,6.5),
 ("Hankook Dynapro HP2 (RA33)",     256.99, 80,65000,3.0,6.3),
 ("Milestar Tru-Trac SU",           114.96,  0,65000,3.0,4.2),
 ("Michelin CrossClimate2",         289.99, 70,60000,6.0,8.3),
 ("Continental SecureContact AW",   257.99,110,60000,4.0,8.5),
 ("Goodyear Assurance WeatherReady 2",280.99,80,60000,6.0,7.8),
 ("Goodyear Assurance ComfortDrive",240.99, 80,60000,4.0,6.5),
 ("Kumho Crugen Premium KL33",      194.50,  0,60000,3.0,6.0),
 ("General AltiMAX 365AW",          224.80,  0,60000,6.0,6.8),
 ("Sailun Atrezzo 4S",              191.06,  0,60000,6.0,5.8),
 ("Milestar MS932 Sport",           151.95,  0,60000,3.0,4.5),
 ("Michelin Primacy A/S (OE)",      260.00, 70,55000,0.0,6.5),
 ("Michelin Primacy MXM4",          224.08, 70,55000,2.0,6.5),
 ("Vredestein Quatrac Pro+",        255.77,100,55000,6.0,7.5),
 ("Hankook iON evo AS SUV",         245.00,  0,50000,1.0,8.8),
 ("Continental ExtremeContact DWS06+",254.99,110,50000,9.0,9.5),
 ("Pirelli Scorpion Zero AS Plus 3 ELECT",259.00,0,50000,5.0,9.0),
 ("Michelin Primacy Tour A/S",      300.06, 70,45000,1.0,6.6),
 ("Goodyear ElectricDrive 2",       287.99, 80,45000,1.0,6.5),
]
rows=[]
for n,p,r,w,pen,perf in T:
    tot=p*4-r+INSTALL; life=w*LF
    tc=tot/life*100; ec=base*(1+pen/100)*100; cpm=tc+ec
    rows.append([n,tot,life,tc,ec,cpm,perf,cpm-perf*PERF_RATE])

print(f"=== PURE COST (unchanged) ===")
for i,r in enumerate(sorted(rows,key=lambda x:x[5])[:6],1): print(f"{i}. {r[0]:38} {r[5]:.2f}")

print(f"\n=== PERFORMANCE-WEIGHTED (grip worth {PERF_RATE}c/mi per point) ===")
h=f"{'#':>3} {'Tire':38}{'Instd':>7}{'Life':>7}{'¢/mi':>7}{'Grip':>6}{'Adj':>7}{'Rank chg':>9}"
print(h);print('-'*len(h))
bycost={r[0]:i for i,r in enumerate(sorted(rows,key=lambda x:x[5]),1)}
adj=sorted(rows,key=lambda x:x[7])
for i,r in enumerate(adj,1):
    d=bycost[r[0]]-i
    chg=f"+{d}" if d>0 else (str(d) if d<0 else "—")
    print(f"{i:>3} {r[0]:38}{r[1]:7.0f}{r[2]:7.0f}{r[5]:7.2f}{r[6]:6.1f}{r[7]:7.2f}{chg:>9}")
mx=max(r[7] for r in adj)
print("\nbars:")
for r in adj: print(f"{r[0]:38} {r[7]/mx*100:.1f}%")
