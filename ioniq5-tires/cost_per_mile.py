# 2022 Ioniq 5 SEL AWD - 235/55R19 tire cost/mile model
KWH_PER_MI = 0.34          # EPA: 34 kWh/100 mi, 2022 Ioniq 5 AWD Long Range
ELEC = 0.1844              # $/kWh, EIA US avg residential, May 2026
INSTALL = 140.0            # mount/balance/valve service/disposal, set of 4
LIFE_FACTOR = 0.75         # realistic tread life on a 4,600 lb AWD EV vs warranty

# name, $/tire, mfr rebate (set of 4, active Aug 2026), warranty mi, energy penalty % vs OE
T = [
 ("Michelin Primacy A/S (OE)",            260.00,  70, 55000, 0.0),
 ("Kumho Crugen HP71 / HP71 EV",          259.35,   0, 65000, 0.5),
 ("Hankook iON evo AS SUV",               245.00,   0, 50000, 1.0),
 ("Goodyear ElectricDrive 2",             287.99,  80, 45000, 1.0),
 ("Continental SecureContact AW",         257.99, 110, 60000, 4.0),
 ("Continental CrossContact LX25",        230.00, 110, 65000, 3.0),
 ("Continental CrossContact RX",          179.96, 110, 45000, 3.0),
 ("Continental ExtremeContact DWS06+",    254.99, 110, 50000, 9.0),
 ("Michelin CrossClimate2",               289.99,  70, 60000, 6.0),
 ("Goodyear Assurance WeatherReady 2",    280.99,  80, 60000, 6.0),
 ("Vredestein Quatrac Pro+",              255.77, 100, 55000, 6.0),
 ("Pirelli Scorpion AS Plus 3",           244.35,   0, 70000, 3.0),
 ("Toyo Open Country Q/T",                265.17,   0, 65000, 3.0),
 ("Hankook Dynapro HP2 (RA33)",           256.99,  80, 65000, 3.0),
 ("Kumho Crugen Premium KL33",            238.70,   0, 60000, 3.0),
 ("General AltiMAX 365AW",                224.80,   0, 60000, 6.0),
 ("Hankook Weatherflex GT",               238.00,  80, 60000, 6.0),
 ("Sailun Atrezzo 4S",                    191.06,   0, 60000, 6.0),
 ("Milestar MS932 Sport",                 151.95,   0, 60000, 3.0),
 ("Milestar Tru-Trac SU",                 114.96,   0, 65000, 3.0),
]

base_energy = KWH_PER_MI * ELEC
rows = []
for n, p, reb, war, pen in T:
    set4 = p * 4
    net = set4 - reb
    total = net + INSTALL
    life = war * LIFE_FACTOR
    tire_cpm = total / life * 100
    en_cpm = base_energy * (1 + pen/100) * 100
    rows.append((n, set4, reb, net, total, life, tire_cpm, en_cpm, tire_cpm + en_cpm))

print(f"baseline energy: {base_energy*100:.2f} c/mi\n")
hdr = f"{'Tire':36}{'Set4':>8}{'Reb':>6}{'Net':>9}{'+Inst':>9}{'Life':>8}{'Tire c/mi':>11}{'Energy':>8}{'TOTAL':>8}"
print(hdr); print("-"*len(hdr))
for r in sorted(rows, key=lambda x: x[8]):
    print(f"{r[0]:36}{r[1]:8.0f}{r[2]:6.0f}{r[3]:9.0f}{r[4]:9.0f}{r[5]:8.0f}{r[6]:11.2f}{r[7]:8.2f}{r[8]:8.2f}")
