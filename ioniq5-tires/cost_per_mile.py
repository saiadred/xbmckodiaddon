# 2022 Ioniq 5 SEL AWD - 235/55R19 cost-per-mile model (expanded catalog)
KWH=0.34; ELEC=0.1844; INSTALL=140.0; LF=0.75
base=KWH*ELEC
# name, $/tire (lowest credible retail), mfr rebate/set, warranty mi, energy penalty %, source
T=[
 ("Continental TrueContact Tour 54",210.23,110,80000,3.0),
 ("Bridgestone Alenza AS Ultra",    258.78, 80,80000,4.0),
 ("Michelin Defender2",             254.99, 70,80000,5.0),
 ("Continental CrossContact LX25",  224.99,110,70000,3.0),
 ("Firestone Destination LE3",      158.70,  0,70000,4.0),
 ("Pirelli Scorpion AS Plus 3",     244.35,  0,70000,3.0),
 ("Hankook Weatherflex GT",         238.00, 80,70000,6.0),
 ("Kumho Crugen HP71 / HP71 EV",    193.90,  0,65000,0.5),
 ("Toyo Open Country Q/T",          265.17,  0,65000,3.0),
 ("Hankook Dynapro HP2 (RA33)",     256.99, 80,65000,3.0),
 ("Milestar Tru-Trac SU",           114.96,  0,65000,3.0),
 ("Michelin CrossClimate2",         289.99, 70,60000,6.0),
 ("Continental SecureContact AW",   257.99,110,60000,4.0),
 ("Goodyear Assurance WeatherReady 2",280.99,80,60000,6.0),
 ("Goodyear Assurance ComfortDrive",240.99, 80,60000,4.0),
 ("Kumho Crugen Premium KL33",      194.50,  0,60000,3.0),
 ("General AltiMAX 365AW",          224.80,  0,60000,6.0),
 ("Sailun Atrezzo 4S",              191.06,  0,60000,6.0),
 ("Milestar MS932 Sport",           151.95,  0,60000,3.0),
 ("Michelin Primacy A/S (OE)",      260.00, 70,55000,0.0),
 ("Michelin Primacy MXM4",          224.08, 70,55000,2.0),
 ("Vredestein Quatrac Pro+",        255.77,100,55000,6.0),
 ("Hankook iON evo AS SUV",         245.00,  0,50000,1.0),
 ("Continental ExtremeContact DWS06+",254.99,110,50000,9.0),
 ("Pirelli Scorpion Zero AS Plus 3 ELECT",259.00,0,50000,5.0),
 ("Michelin Primacy Tour A/S",      300.06, 70,45000,1.0),
 ("Goodyear ElectricDrive 2",       287.99, 80,45000,1.0),
]
rows=[]
for n,p,r,w,pen in T:
    s4=p*4; tot=s4-r+INSTALL; life=w*LF
    tc=tot/life*100; ec=base*(1+pen/100)*100
    rows.append((n,s4,r,tot,life,tc,ec,tc+ec,25000*(tc+ec)/100))
rows.sort(key=lambda x:x[7])
h=f"{'Tire':38}{'Set4':>7}{'Reb':>5}{'Instd':>7}{'Life':>7}{'Tire¢':>7}{'Enr¢':>7}{'TOT¢':>7}{'$/25k':>7}"
print(h);print('-'*len(h))
for r in rows: print(f"{r[0]:38}{r[1]:7.0f}{r[2]:5.0f}{r[3]:7.0f}{r[4]:7.0f}{r[5]:7.2f}{r[6]:7.2f}{r[7]:7.2f}{r[8]:7.0f}")
tc=[r[5] for r in rows]; ec=[r[6] for r in rows]; tot=[r[7] for r in rows]
print(f"\ntire  spread {min(tc):.2f}-{max(tc):.2f} = {max(tc)-min(tc):.2f}")
print(f"energy spread {min(ec):.2f}-{max(ec):.2f} = {max(ec)-min(ec):.2f}")
print(f"max bar ref {max(tot):.2f}")
for r in rows: print(f"{r[0]:38} bar={r[7]/max(tot)*100:.1f}%")
