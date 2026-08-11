# 2022 Ioniq 5 SEL AWD, FLORIDA - wet/dry prioritized, hydroplaning-aware
KWH=0.34; ELEC=0.1844; INSTALL=140.0; LF=0.72; RATE=0.30; WET_W=0.60
base=KWH*ELEC
# name, $/tire, rebate, warranty, energy%, wet(hydro-adj), dry, tread/32, class
T=[
 ("Continental ExtremeContact DWS06+",254.99,110,50000,9.0,9.2,8.9,10.0,"UHP A/S"),
 ("Pirelli Scorpion Zero AS Plus 3 ELECT",259.00,0,50000,5.0,9.0,9.2,10.0,"UHP A/S · EV"),
 ("Toyo Proxes Sport 2",247.00,0,25000,8.0,9.0,9.6,9.2,"Summer"),
 ("Yokohama ADVAN Sport V107",314.00,0,25000,8.0,9.0,9.7,9.0,"Summer"),
 ("Continental ContiSportContact 5",244.00,110,50000,7.0,8.8,9.4,9.0,"Summer"),
 ("Hankook iON evo AS SUV",245.00,0,50000,1.0,8.8,8.5,10.0,"EV"),
 ("Continental SecureContact AW",257.99,110,60000,4.0,8.7,7.8,11.0,"All-weather"),
 ("Continental CrossContact UHP",221.94,110,50000,7.0,8.6,9.0,10.0,"Summer"),
 ("Kumho Ecsta Sport A/S",219.00,0,50000,7.0,8.5,8.8,10.3,"UHP A/S"),
 ("Goodyear Eagle F1 Asym 3 SUV",169.11,0,30000,7.0,8.3,9.0,9.0,"Summer"),
 ("Continental ContiSportContact 5 SUV",197.00,110,50000,6.0,8.0,9.0,8.0,"Summer"),
 ("Michelin CrossClimate2",289.99,70,60000,6.0,7.9,7.5,10.0,"All-weather"),
 ("Goodyear Assurance WeatherReady 2",280.99,80,60000,6.0,7.9,7.2,11.0,"All-weather"),
 ("Pirelli Scorpion AS Plus 3",244.35,0,70000,3.0,7.8,7.6,11.0,"Touring"),
 ("Pirelli Scorpion WeatherActive",269.66,0,60000,6.0,7.8,7.4,11.0,"All-weather"),
 ("Vredestein Quatrac Pro+",255.77,100,55000,6.0,7.6,7.4,10.0,"All-weather"),
 ("Continental CrossContact LX25",224.99,110,70000,3.0,7.3,7.0,12.0,"Touring"),
 ("Bridgestone Alenza AS Ultra",258.78,80,80000,4.0,7.3,7.4,10.0,"Touring"),
 ("Continental TrueContact Tour 54",210.23,110,80000,3.0,7.1,6.7,11.0,"Touring"),
 ("Hankook Weatherflex GT",238.00,80,70000,6.0,7.1,6.9,10.5,"All-weather"),
 ("General AltiMAX 365AW",224.80,0,60000,6.0,6.8,6.6,10.0,"All-weather"),
 ("Michelin Primacy Tour A/S",300.06,70,45000,1.0,6.6,6.5,9.0,"Touring"),
 ("Kumho Crugen HP71 / HP71 EV",193.90,0,65000,0.5,6.5,6.1,11.0,"Touring"),
 ("Toyo Open Country Q/T",265.17,0,65000,3.0,6.5,6.5,10.5,"Touring"),
 ("Goodyear Assurance ComfortDrive",240.99,80,60000,4.0,6.6,6.4,10.5,"Touring"),
 ("Michelin Primacy A/S",260.00,70,55000,0.0,6.4,6.4,8.5,"OE touring"),
 ("Michelin Primacy MXM4",224.08,70,55000,2.0,6.5,6.4,10.0,"Touring"),
 ("Goodyear ElectricDrive 2",287.99,80,45000,1.0,6.5,6.4,10.0,"EV"),
 ("Michelin Defender2",254.99,70,80000,5.0,6.4,6.6,10.5,"Touring"),
 ("Hankook Dynapro HP2 (RA33)",256.99,80,65000,3.0,6.3,6.3,10.0,"Touring"),
 ("Kumho Crugen Premium KL33",194.50,0,60000,3.0,6.1,5.9,10.0,"Touring"),
 ("Firestone Destination LE3",158.70,0,70000,4.0,6.1,6.0,11.0,"Touring"),
 ("Sailun Atrezzo 4S",191.06,0,60000,6.0,5.8,5.8,10.0,"All-weather"),
 ("Milestar MS932 Sport",151.95,0,60000,3.0,4.6,4.4,10.0,"Value"),
 ("Westlake Foray RP218",90.06,0,55000,4.0,4.4,4.2,10.0,"Value"),
 ("Milestar Tru-Trac SU",114.96,0,65000,3.0,4.3,4.1,10.0,"Value"),
]
rows=[]
for n,p,r,w,pen,wet,dry,td,cls in T:
    tot=p*4-r+INSTALL; life=w*LF
    cpm=tot/life*100+base*(1+pen/100)*100
    g=WET_W*wet+(1-WET_W)*dry
    rows.append(dict(n=n,cls=cls,tot=tot,life=life,cpm=cpm,wet=wet,dry=dry,td=td,g=g))
byg=sorted(rows,key=lambda x:-x["g"])
print("=== GRIP FIRST (wet 60 / dry 40, hydroplaning-adjusted) ===")
print(f"{'#':>3} {'Tire':38}{'Class':13}{'Wet':>5}{'Dry':>5}{'Grip':>6}{'Tread':>7}{'¢/mi':>7}")
for i,r in enumerate(byg,1):
    print(f"{i:>3} {r['n']:38}{r['cls']:13}{r['wet']:5.1f}{r['dry']:5.1f}{r['g']:6.2f}{r['td']:6.1f}\"{r['cpm']:7.2f}")
# Pareto frontier: nothing cheaper AND grippier
front=[r for r in rows if not any(o["cpm"]<=r["cpm"] and o["g"]>r["g"] for o in rows)]
front.sort(key=lambda x:x["cpm"])
print("\n=== VALUE FRONTIER (best grip available at each cost) ===")
prev=None
for r in front:
    d=f"  (+{r['cpm']-prev['cpm']:.2f}¢ buys +{r['g']-prev['g']:.2f} grip)" if prev else ""
    print(f"{r['cpm']:6.2f}¢  grip {r['g']:5.2f}  {r['n']:38}{d}")
    prev=r
