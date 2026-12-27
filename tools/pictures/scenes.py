"""One scene per project. Each states its purpose first; `say` is what a reader should be able to say after three seconds."""
import json, pathlib
from parts import *
SORA = json.loads((pathlib.Path(__file__).parent/'sora.json').read_text())['sora']

def coe_quota():
    b, u = 168, 3.1
    o = sky('#8fd0f5', '#e4f5ff', 'q') + f"<circle cx='26' cy='34' r='14' fill='{SUN}'/>" + hdb(6,72,62,96) + hdb(146,92,52,76,'#dbeaf5','#b9d3e6') + ground(b, NAVY)
    o += stack(56,b,10,u,fill='#f7f9fc',edge='#7ea4c9',paper=True) + stack(106,b,16.2,u,fill='#f7f9fc',edge='#1d5c9c',delay=.3,paper=True)
    o += stack(222,b,10,u) + stack(282,b,38.7,u,delay=.5) + moving(bobbing(car(282,b-38.7*u-2,s=.95)), y=88, delay=.6) + person(162,b)
    o += text(106,b-16.2*u-9,'+62%',17,weight=800) + text(256,b-38.7*u+16,'+287%',19,weight=800,anchor='end')
    for x,t in ((56,'2010'),(106,'2026'),(222,'2010'),(282,'2026')): o += text(x,b+13,t,11.5,'#dbe4ee',400)
    return o + text(81,b+27,'Cat A COEs on offer',12.5,WHITE,700) + text(252,b+27,'Cat A COE price',12.5,WHITE,700)

def gst():
    b, H, sc = 158, 62, 56/1.02
    W = {2023:1.02, 2024:.97}
    o = "<rect width='360' height='200' fill='#f3e6f7'/>" + ''.join(f"<rect x='{i*37-4}' y='{j*34-6}' width='35' height='32' rx='2' fill='#f9f1fb'/>" for i in range(10) for j in range(5))
    o += "<rect y='159' width='360' height='41' fill='#e2c9ea'/><rect y='159' width='360' height='4' fill='#6a3c75'/>"
    for i, y in enumerate(range(2016, 2027)):
        x, v = 20+i*29.4, W.get(y, 0)
        if v:
            o += f"<rect class='up' style='animation-delay:{.5 if y==2023 else 1}s' x='{x+1.5}' y='{b-v*sc:.1f}' width='19' height='{v*sc:.1f}' fill='{WATER}'/>" + tap(x+14, b-H-12)
        o += glass(x,b,22,H,'#1c6fa8' if v else '#8a6b96') + text(x+11,b+15,'’'+str(y)[2:],12,INK if v else INK2,800 if v else 400)
    o += dashed(14,346,b-.93*sc,'#6a3c75') + f"<path d='M16 {b-H-12} h16' stroke='#6a3c75' stroke-width='1.8' stroke-dasharray='4 4'/>" + text(37,b-H-8,'full tax rise',12.5,INK2,anchor='start')
    for cx, a, p in ((186,'2023: GST 8%','+1.02%'),(306,'2024: GST 9%','+0.97%')):
        o += f"<rect x='{cx-46}' y='12' width='92' height='20' rx='4' fill='#6a3c75'/>" + text(cx,26.5,a,12.5,WHITE,700) + text(cx,50,p,16,weight=800)
    return o + text(180,b+33,'Water price rise each January (empty: none)',13)

def wage_ladder():
    b, h = 170, 78; H = h*1.246
    o = sky('#bfe8ff','#f4fbef','w') + hdb(150,60,58,110,'#dcebdc','#bfd9c1') + ground(b,'#926518') + hedge(42,b,96,h,'#8fc98a','#a9d9a3') + hedge(220,b,96,H,HEDGE,'#4fae69',"class='up' style='animation-delay:.4s'")
    o += dashed(138,316,b-h) + ladder(196,b-H-6,b) + person(90,b-h,'#5b6f86',apron=WHITE,s=.9) + moving(person(268,b-H,RED,hat=SUN,s=.9), y=H, delay=.4)
    return o + text(12,26,'Bottom pay rose about 25% more',15,weight=800,anchor='start') + text(12,42,'heights show the rise, not the pay',12,INK2,anchor='start') + text(180,58,'wage ladder',13,INK2,700) + text(90,b+19,'Low-paid jobs, no ladder',13,WHITE,700) + text(268,b+19,'Landscape workers',13,WHITE,700)

def coe_timing():
    b = 166   # 50 coins; perfect foresight is worth one of them (about 2%)
    o = sky('#2b2d6b','#7a6bb8','t') + ''.join(f"<circle cx='{x}' cy='{y}' r='1.3' fill='#fff'/>" for x,y in ((20,20),(70,28),(104,14),(24,84))) + ground(b,'#1b1c48')
    o += f"<circle cx='88' cy='{b-46}' r='27' fill='#bfe0ff' opacity='.92'/><path d='M74 {b-60} q8 -9 18 -8' stroke='#fff' stroke-width='3.5' fill='none' stroke-linecap='round'/><path d='M66 {b-22} h44 l7 22 h-58z' fill='{COIN}'/>" + car(88,b-38,s=.62) + person(36,b,'#ff7a59',arm=True)
    coin = lambda x, y, r, w=1: f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='{COIN}' stroke='{COIN_EDGE}' stroke-width='{w}'/>"
    for i in range(50):
        x, y = 150+(i%10)*21, 154-(i//10)*21
        o += f"<circle cx='{x}' cy='{y}' r='8.8' fill='none' stroke='#fff' stroke-width='1.4' stroke-dasharray='3 3'/>" if i == 49 else coin(x,y,9)
    o += moving(coin(339,34,9,1), y=36, delay=.5) + text(322,32,'1 coin in 50',17,WHITE,800,'end') + text(322,49,'saved by always picking a month’s cheaper round',12.5,'#e4e0ff',600,'end')
    return o + text(76,b+21,'Seeing the future',13,WHITE,700) + text(244,b+21,'Price of a Cat A COE',13,WHITE,700)

def win_rate():
    b = 168; line = 92
    o = sky('#ffe3b8','#fff6e6','r') + ground(b,'#8a4b12') + "<rect x='0' y='150' width='360' height='18' fill='#c97a35'/>"
    for i, (x, bid, c) in enumerate(((70,34,'#0048b1'),(180,22,'#098265'),(278,-38,'#8a93a0'))):
        won = bid > 0; top = line-bid
        o += person(x, b-18, c, s=1.05, mood=1 if won else -1)
        tag = f"<path d='M{x+22} {b-40} V{top+8}' stroke='#7a4a12' stroke-width='3'/><rect x='{x+2}' y='{top-10}' width='40' height='22' rx='4' fill='{HEDGE if won else WHITE}' stroke='{HEDGE if won else INK2}' stroke-width='1.5'/>"
        tag += f"<path d='M{x+15} {top+1} l5 5 l9 -10' stroke='#fff' stroke-width='3' fill='none' stroke-linecap='round' stroke-linejoin='round'/>" if won else f"<path d='M{x+16} {top-5} l12 12 m0 -12 l-12 12' stroke='{INK2}' stroke-width='2.6' stroke-linecap='round'/>"
        o += moving(tag, y=50 if won else 14, delay=.2+i*.25)
    o += dashed(12,348,line,RED) + text(6,line-6,'cut-off price',12.5,'#a32b22',700,'start')
    return o + text(348,34,'2 in 3 bids win',19,weight=800,anchor='end') + text(180,b+21,'Bids above the cut-off get a COE',13,WHITE,700)

def car_vs_bike():
    b, u = 168, .78   # 1 = one per cent of the 2022 price
    o = sky('#9adbe0','#e9fbf7','m') + hdb(4,70,50,98,'#cdebea','#a5d3d2') + ground(b,NAVY)
    o += f"<rect x='96' y='{b-143*u:.1f}' width='74' height='{143*u:.1f}' fill='{COIN}' class='up'/>" + f"<rect x='206' y='{b-83*u:.1f}' width='74' height='{83*u:.1f}' fill='{COIN}'/>"
    o += f"<rect x='206' y='{b-100*u:.1f}' width='74' height='{17*u:.1f}' fill='none' stroke='{COIN_EDGE}' stroke-dasharray='3 3'/>" + dashed(60,352,b-100*u,INK2) + text(352,b-100*u-5,'2022 price',12.5,INK2,700,'end')
    o += moving(bobbing(car(133,b-143*u-1,s=1.05)),y=143*u) + moving(motorbike(243,b-83*u),y=-17*u,delay=.4)
    return o + text(184,40,'+43%',19,weight=800,anchor='start') + text(184,57,'2025-26 against 2022',12.5,INK2,anchor='start') + text(243,b-24,'−17%',19,weight=800) + text(133,b+20,'Cat A car COE',13,WHITE,700) + text(243,b+20,'Motorcycle COE',13,WHITE,700)

def flat_years():
    b, u = 170, 19   # one block = one year of a household's pay
    o = sky('#ffcfa8','#fff3e4','h') + f"<circle cx='341' cy='56' r='13' fill='{SUN}'/>" + ground(b,'#951a0f')
    for i,(x,n,y) in enumerate(((70,5.43,2013),(180,4.04,2019),(290,5.04,2025))):
        k = int(n)
        for j in range(k+1):
            h = u if j<k else (n-k)*u; top = b-j*u-h
            if h < 1.2: continue
            o += f"<rect class='drop' style='animation-delay:{i*.3+j*.06:.2f}s' x='{x-30}' y='{top+.5:.1f}' width='60' height='{h-1:.1f}' rx='1.5' fill='#fff' stroke='#c76c56'/>"
        t = b-n*u
        o += moving(f"<rect x='{x-22}' y='{t-30:.1f}' width='44' height='30' fill='#c76c56'/>" + ''.join(f"<rect x='{x-16+c*12}' y='{t-25+q*12:.1f}' width='8' height='7' fill='#fff3e4'/>" for c in range(3) for q in range(2)), y=-26, delay=i*.3+.4)
        o += text(x,b-u*1.5+4.5,f'{n:.1f}',17,weight=800) + text(x,b-u*.5+4.5,'years',12,INK2) + text(x,b+20,str(y),13,WHITE,700)
    return o + text(8,24,'Years of household pay for a 4-room resale flat',13.5,weight=700,anchor='start')

def loan_tide():
    b, k = 176, 30; X = lambda i: i*360/(len(SORA)-1)   # sea level = the bank benchmark, pier = HDB's 2.6%
    o = sky('#ffd9c9','#fff4ee','l') + hdb(14,b-2.6*k-66,50,66,'#f0b9a4','#fff4ee')
    pts = ' '.join(f"{X(i):.1f} {b-v*k:.1f}" for i, v in enumerate(SORA)); y = b-2.6*k
    for x in range(14,360,38): o += f"<rect x='{x}' y='{y}' width='5' height='{200-y}' fill='#7a4a12'/>"
    o += f"<path class='wipe' d='M0 200 L{pts.replace(' ',' ',1)} L360 200z' fill='{WATER}' opacity='.86'/><rect y='{y-4}' width='360' height='7' fill='#951a0f'/>"
    o += person(112,y-4,'#951a0f') + text(140,y-12,'HDB loan 2.6%',14,'#7a140b',800,'start')
    o += text(180,195,'Benchmark, before the bank’s margin',13,INK,700) + text(352,24,'Bank benchmark higher: Nov 2022 to Feb 2025',13,INK,800,'end')
    return o + text(6,195,'2010',12,INK,700,'start') + text(354,195,'2026',12,INK,700,'end')

def road_cars():
    o = sky('#a8dcf5','#eefaf4','e') + hdb(8,8,46,40) + hdb(304,4,50,44)
    for yr, y, n, kmh, d in ((2005,46,4,27,0),(2017,122,5,30,.3)):
        o += f"<rect y='{y}' width='360' height='50' fill='#4a5563'/><path d='M0 {y+46} H360' stroke='#fff' stroke-width='2' stroke-dasharray='14 10'/>"
        for i in range(n):
            x = 66+(i+.5)*(214/n)
            o += f"<g class='drive' style='--x:{-300-i*6}px;animation-delay:{d}s'>" + car(x,y+37,('#e2483d','#ffc93c','#2f9be0','#fff','#2f8f4e')[i],.74) + "</g>"
        o += f"<rect y='{y}' width='62' height='50' fill='{NAVY}'/><rect x='284' y='{y}' width='76' height='50' fill='{NAVY}'/>" + text(31,y+31,yr,16,WHITE,800) + text(322,y+27,kmh,21,SUN,800) + text(322,y+42,'km/h',12,WHITE,600)
    return o + text(180,34,'A quarter more cars owned per lane',15,weight=800) + text(180,114,'Speed rose too. COE or ERP? The data cannot say.',13,INK,700) + text(180,191,'Main roads. Speed is at peak hour',13,INK2)

def yen_balloons():
    m, u = 88, .62   # heights are shares of the whole rise: 31 up, 73 down (a 4% remainder runs the other way)
    o = sky('#7fc7ee','#f1fbf8','y') + ''.join(f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r*.32}' fill='#fff' opacity='.8'/>" for x,y,r in ((40,52,26),(322,40,28),(60,170,26)))
    o += "<path d='M196 200 L262 172 L300 178 L330 164 L360 184 V200z' fill='#23645a'/>" + dashed(24,336,m,INK2) + text(24,m-6,'2021',12.5,INK2,700,'start') + text(12,24,'The S$ gained on the yen. Whose move?',14,weight=800,anchor='start')
    for x, dy, c, l, ink in ((104,-31*u,'#c9372c','S$',WHITE),(250,73*u,'#f4efe6','¥',INK)):
        o += f"<path d='M{x+36} {m} V{m+dy:.1f}' stroke='{INK}' stroke-width='3'/><path d='M{x+31} {m+dy+(7 if dy<0 else -7):.1f} L{x+36} {m+dy:.1f} l5 {7 if dy<0 else -7}' stroke='{INK}' stroke-width='3' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
        o += moving(balloon(x,m+dy,c,l,.92,ink), y=-dy, delay=.3)
    return o + text(152,m-31*u-6,'The S$ rose:',13,weight=700,anchor='start') + text(152,m-31*u+11,'under a third of the gain',14,weight=800,anchor='start') + text(220,m+73*u-5,'The yen fell:',13,weight=700,anchor='end') + text(220,m+73*u+15,'nearly ¾ of the gain',18,weight=800,anchor='end')

def voucher_plate():
    b, k = 158, 26   # cents on a S$5 plate: 1.2 found, 2.5 was the line set in advance
    o = "<rect width='360' height='200' fill='#fff1cf'/>" + ''.join(f"<rect x='{i*40}' width='20' height='26' fill='#e2483d'/>" for i in range(9)) + "<rect y='26' width='360' height='5' fill='#b52f26'/>" + ground(b,'#7a4a12')
    o += f"<ellipse cx='112' cy='{b-8}' rx='74' ry='13' fill='#fff' stroke='#cfd7e1' stroke-width='2'/><path d='M66 {b-12} q8 -36 40 -36 t38 36z' fill='#fffaf0' stroke='#e3d7bd'/>" + ''.join(f"<rect x='{116+i*11}' y='{b-31+i*2}' width='9' height='21' rx='3' fill='#e8a95b' stroke='#a8642a'/>" for i in range(5)) + f"<circle cx='78' cy='{b-16}' r='5' fill='#7ec46b'/><circle cx='89' cy='{b-15}' r='5' fill='#7ec46b'/>"
    o += text(12,54,'At five CDC voucher launches, a S$5 plate rose',14,weight=800,anchor='start') + f"<rect class='up' x='246' y='{b-1.2*k:.1f}' width='48' height='{1.2*k:.1f}' fill='{COIN}' stroke='{COIN_EDGE}'/>"
    o += dashed(222,318,b-2.5*k,RED) + text(214,b-2.5*k+4,'my test: 2.5 cents or more',12.5,'#a32b22',700,'end')
    return o + text(270,b-1.2*k-7,'about 1 cent',16,weight=800) + text(348,b+18,'more than usual against restaurants,',13,WHITE,700,'end') + text(348,b+34,'within normal swings',13,WHITE,700,'end')

def flats_town():
    b, u = 164, .87   # u = one thousand dollars of COE premium: 36.753 in 2020, 106.219 in 2023 (yearly averages in the article)
    lo, hi = b-36.753*u, b-106.219*u
    o = sky('#a9d8f2','#fdf3e3','f') + ''.join(f"<rect x='{x}' y='{b-h}' width='{w}' height='{h}' fill='#c3d9e8'/>" for x,w,h in ((190,14,58),(256,12,64))) + ground(b,'#951a0f')
    o += f"<path d='M84 {hi-6:.1f} V{b} M148 {hi-6:.1f} V{b}' stroke='{INK2}' stroke-width='3'/>" + ''.join(f"<path d='M84 {b-k*20*u:.1f} H148' stroke='{INK2}' stroke-width='1' opacity='.45'/>" for k in range(1,6))
    o += dashed(84,148,lo,INK) + text(78,lo-3,'2020',12.5,INK2,700,'end') + text(78,lo+12,'$37,000',14,INK2,700,'end')
    rope = f"<path d='M140 {hi-12:.1f} C164 {hi-14:.1f} 172 {hi+4:.1f} 170 {hi+24:.1f} v5 a6.500 6.500 0 1 0 12 -2' stroke='#7a4a12' stroke-width='3' fill='none' stroke-linecap='round'/>"
    o += moving(f"<rect x='82' y='{hi:.1f}' width='68' height='5' fill='{COIN}' stroke='{COIN_EDGE}'/>" + car(116,hi) + rope, y=lo-hi, delay=.3) + text(78,hi+5,'2023',12.5,INK2,700,'end') + text(78,hi+22,'$106,000',17,weight=800,anchor='end')
    for x, w, h in ((214,40,74),(276,74,48)): o += hdb(x,b-h,w,h,'#fff','#e0a89b') + f"<rect x='{x-2}' y='{b-h-4}' width='{w+4}' height='5' fill='#c76c56'/>"   # a tower and a slab: their heights are not prices
    o += f"<circle cx='222' cy='{b-84}' r='5' fill='none' stroke='#7a4a12' stroke-width='2.6'/>" + text(180,66,'no clear link',13.5,'#7a4a12',800,'start')
    o += text(352,20,'When COEs rose, HDB flat prices near town',14,weight=800,anchor='end') + text(352,37,'did not clearly rise more than further out.',14,weight=800,anchor='end')
    return o + text(110,b+16,'COE price, yearly average',12.5,WHITE,700) + text(234,b+16,'near town',13,WHITE,700) + text(313,b+16,'further out',13,WHITE,700) + text(352,b+31,'Main test, 2016 to 2026. Nine side checks gave mixed answers.',12,'#ffe3da',600,'end')

# page: (draw, say, alt)
SCENES = {
 '2026-08-22': (coe_quota, 'There are more Category A certificates than in 2010, and the price still shot up.', 'Two piles of certificates and two piles of coins, 2010 and 2026. Category A certificates rose 62 per cent; the Category A price rose 287 per cent, with a car on top.'),
 '2026-09-08': (gst, 'Water prices moved only in the two Januaries when GST rose, by about the tax.', 'Eleven glasses, one for each January from 2016 to 2026. Only 2023 and 2024 hold water: 1.02 and 0.97 per cent, at about the line for the full tax rise.'),
 '2026-10-31': (wage_ladder, 'The lowest-paid landscape workers, who got a wage ladder, saw pay rise about a quarter more.', 'Two workers on hedges. The landscape worker, beside a ladder, stands higher than a worker in a low-paid job without one. The landscape worker’s bottom pay rose about 25 per cent more; heights show growth, not pay.'),
 '2026-08-29': (coe_timing, 'Always picking the cheaper of a month’s two COE rounds, which nobody can, saves only about 2%.', 'A crystal ball beside a pile of fifty coins. Always picking the cheaper of a month’s two rounds takes away one coin, about 2 per cent of the price.'),
 '2026-09-05': (win_rate, 'Two in three COE bids win: the ones above the cut-off price.', 'Three bidders. Two hold bids above the price line and win; one is below it and does not.'),
 '2026-09-12': (car_vs_bike, 'Since 2022 the Category A car COE went up and the motorcycle COE went down.', 'From the same 2022 level, the Category A car premium is 43 per cent higher and the motorcycle premium 17 per cent lower in 2025 to 2026.'),
 '2026-09-19': (flat_years, 'A 4-room resale flat costs fewer years of pay than in 2013, but more than in 2019.', 'Three piles of blocks, one block for each year of median household income from work: 5.4 years in 2013, 4.0 in 2019, 5.0 in 2025.'),
 '2026-10-03': (loan_tide, 'The HDB rate stayed flat while the banks’ benchmark rose above it for a while, then sank back.', 'A pier at 2.6 per cent, the HDB loan rate, over a sea whose level is the 3-month SORA benchmark from 2010 to 2026. The sea covers the pier for 28 months.'),
 '2026-10-17': (road_cars, 'More cars owned for each lane of main road, speed rose too, and the data cannot say whether COE or ERP did it.', 'Cars owned for each kilometre of main-road lane rose by a quarter from 2005 to 2017, drawn as four cars and five. Peak-hour speed was 27 km/h, then 30.'),
 '2026-11-14': (yen_balloons, 'Most of the Singapore dollar’s gain on the yen was the yen falling.', 'Two balloons that started level. The Singapore dollar rose by 31 per cent of the gap and the yen fell by 73 per cent of it; a 4 per cent remainder runs the other way.'),
 '2027-01-09': (flats_town, 'When COE prices rose, HDB flats near town did not clearly gain more than flats further out.', 'A car on a lift rises from about 37,000 to about 106,000 dollars, the average COE premium in 2020 and in 2023. Its rope hangs loose, tied to neither of two HDB blocks, one near town and one further out. From 2016 to 2026 the main test found no clear extra gain near town when COE premiums rose, though a small one either way is possible; nine side checks gave mixed answers. The heights of the blocks are not prices.'),
 '2026-12-12': (voucher_plate, 'Hawker food rose about a cent more than usual at five CDC voucher launches, within normal swings.', 'A five-dollar plate of food and a small pile: on average about 1 cent more than usual against restaurant prices at five launches, within normal swings and under 2.5 cents, the line fixed in advance.'),
}

LTA, DOS = 'Land Transport Authority via data.gov.sg', 'Department of Statistics Singapore'
CREDIT = {   # what the page prints under the picture: source, dates
 '2026-08-22': (LTA, '2010 and 2026 to August'),
 '2026-08-29': (LTA, 'January 2010 to July 2026'),
 '2026-09-05': (LTA, 'January 2010 to August 2026'),
 '2026-09-08': (DOS + ' via data.gov.sg', 'January 2016 to January 2026'),
 '2026-09-12': (LTA, '2022 and January 2025 to August 2026'),
 '2026-09-19': ('HDB and the ' + DOS + ' via data.gov.sg', '2013, 2019 and 2025'),
 '2026-10-03': ('Monetary Authority of Singapore via data.gov.sg', 'January 2010 to July 2026'),
 '2026-10-17': (LTA, '2005 and 2017, arterial roads'),
 '2026-10-31': ('Ministry of Manpower, Occupational Wage Survey', 'June 2009 to 2014 against June 2017 to 2019 and 2022'),
 '2026-11-14': ('Bank for International Settlements', '2021 to 2025'),
 '2027-01-09': ('HDB via data.gov.sg; COE premiums, LTA via SingStat', 'January 2016 to September 2026'),
 '2026-12-12': (DOS, 'five voucher launches, December 2021 to June 2026'),
}
