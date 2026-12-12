"""Preliminary STM BOM. Run to regenerate bom.csv and bom.md beside this file."""
import csv
from pathlib import Path
here = Path(__file__).parent
# subsystem, item, part, qty, unit GBP ex VAT, basis (Q = distributor price found, E = estimate), note
rows = [
("Processor and USB","MCU on own board","STM32H723VGT6 (LQFP-100)",1,9.00,"E",""),
("Processor and USB","25 MHz crystal, USB-C, USBLC6 ESD, SWD header, LEDs","",1,6.00,"E",""),
("Processor and USB","Bring-up dev board","NUCLEO-H723ZG",1,24.14,"Q","RS UK 2102025, 2026-12-03"),
("Processor and USB","USB isolator","ADuM3160 class",1,8.00,"E","breaks PC ground loop"),
("Current readout","Current amplifier op-amp, at head","OPA140AID (SOIC-8)",3,3.50,"E","2 spares (tip ESD); see tia-board.md"),
("Current readout","100 MΩ feedback resistor 1206","Vishay CRHV1206AF100MFKET",3,1.50,"E","listed DigiKey UK, price unchecked"),
("Current readout","Receiver / anti-alias buffer","OPA828ID",1,6.78,"Q","DigiKey UK"),
("Current readout","Matched resistor network for difference receiver","LT5400 class",1,6.00,"E",""),
("Current readout","Input clamps","BAV199",2,0.50,"E",""),
("Current readout","18-bit ADC 100 kSPS ±10.24 V","ADS8699IPW",2,7.71,"Q","DigiKey UK; 1 spare"),
("Scanner and coarse drive","Z-fine DAC 16-bit ±10 V","AD5761RBRUZ",2,11.12,"Q","DigiKey UK; 1 spare"),
("Scanner and coarse drive","Quad DAC: Z offset, X, Y, bias","DAC8734SPFB",1,36.56,"Q","DigiKey UK"),
("Scanner and coarse drive","DAC8734 reference","REF5050 class",1,6.00,"E",""),
("Scanner and coarse drive","Electrode summing amps","OPA2227 class",4,5.00,"E",""),
("Scanner and coarse drive","0.1% 25 ppm thin-film resistors (Z sum, electrodes, bias divider)","",1,6.00,"E",""),
("Scanner and coarse drive","Coarse stack driver, 200 mA, ±15 V rails","OPA552FA",2,6.07,"Q","DigiKey UK; 1 spare"),
("Scanner and coarse drive","Stack shorting relay, normally closed","form B reed relay",2,4.00,"E","1 spare"),
("Power","Boost/inverter to ±17.5 V, 2.4 MHz synced","ADP5070",1,4.50,"E","see power.md"),
("Power","Low-noise LDO +15 V A and +5 V A","LT3045EDD",2,6.79,"Q","DigiKey UK"),
("Power","Low-noise LDO −15 V A","LT3094EDD",1,7.00,"E",""),
("Power","Sync buck 12→5 V D","LMR33630 class",1,2.50,"E",""),
("Power","3.3 V D LDO 500 mA","",1,0.80,"E",""),
("Power","Inductors, Schottkys, rail clamps","",1,6.00,"E",""),
("Power","Input protection + barrel jack","fuse, P-FET, TVS, CM choke",1,6.50,"E",""),
("Power","Bulk/polymer caps, ferrites","",1,8.00,"E",""),
("Power","12 V 25 W adapter","Mean Well GST25A12",1,21.03,"Q","Farnell UK"),
("Boards, enclosure, harness","Generic passives","",1,35.00,"E",""),
("Boards, enclosure, harness","Connectors: HD15 pair, SMA ×4, 2×8 stacking pair + M3 standoffs, expansion header","",1,15.00,"E","stacked PSU"),
("Boards, enclosure, harness","Head temperature sensor (optional)","TMP117",1,4.00,"E",""),
("Boards, enclosure, harness","PCBs: main 120×144, PSU 48×56, head TIA; 4-layer, 5 each","",1,55.00,"E","incl. shipping; 3-board split"),
("Boards, enclosure, harness","SMT assembly for fine-pitch parts","",1,45.00,"E","optional; fewer setups"),
("Boards, enclosure, harness","Enclosure 130×155×86 + panel connectors","",1,55.00,"E",""),
("Boards, enclosure, harness","Harness: thin coax + shielded multicore","",1,30.00,"E",""),
("Scan head mechanics","Piezo buzzer discs ~24 mm (Alexander guide)","Panasonic EFB-RD24C411 or equivalent",10,1.00,"E","user decision 2026-12-03; part may be obsolete, check stock/substitute"),
("Scan head mechanics","Coarse piezo stack 2×2×2 mm, −20…120 V","PI PICMA PL022.31",2,45.00,"E","US list $55; PI UK quote needed; 1 spare"),
("Scan head mechanics","Miniature linear slide","MGN5/MGN7 class",1,15.00,"E","OpenSTM uses BSP715"),
("Scan head mechanics","Machined base, scanner block, sled","outsourced CNC",1,70.00,"E","£0 if self-machined"),
("Scan head mechanics","Tip holder (IC-socket pins, Plastruct tube, 9/16\" steel washers, silver paint), magnets, fasteners","",1,25.00,"E","Alexander disk-scanner guide; user decision 2026-12-03"),
("Tip, sample, consumables","Pt wire 0.30 mm × 10 cm","99.9% Pt",1,30.00,"E","Pt/Ir lab wire +£120"),
("Tip, sample, consumables","HOPG ZYH 10×10×1 mm","ZYH",1,90.00,"E","ZYB +£100"),
("Tip, sample, consumables","Silver paste, tip/sample tools","",1,45.00,"E",""),
("Isolation and frame","2020 extrusion ~4.5 m + brackets","",1,50.00,"E",""),
("Isolation and frame","Steel discs Ø127×12.7","",3,15.00,"E",""),
("Isolation and frame","Aluminium cradle 160×160×4","",1,10.00,"E",""),
("Isolation and frame","Extension springs 11.2 N @160 mm, 0.18 N/mm","",8,3.00,"E","4 + 4 trial"),
("Isolation and frame","FKM pads, eye bolts, adjusters","",1,20.00,"E",""),
("Isolation and frame","Eddy-current magnets + brackets","N52",1,15.00,"E",""),
]
with open(here/"bom.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["subsystem","item","part","qty","unit_gbp_ex_vat","line_gbp_ex_vat","basis","note"])
    for s,i,p,q,u,b,n in rows: w.writerow([s,i,p,q,f"{u:.2f}",f"{q*u:.2f}",b,n])
tot={}
for r in rows: tot[r[0]]=tot.get(r[0],0)+r[3]*r[4]
sub=sum(tot.values()); cont=.15*sub; ex=sub+cont; inc=ex*1.2
quoted=sum(r[3]*r[4] for r in rows if r[5]=="Q")
md=["# Preliminary BOM","","Generated by bom-source.py. Prices are single-unit GBP excluding VAT. Q = distributor price found 2026-12-03 (indicative); E = estimate. Excludes test equipment, tools and most postage.",""]
for sec in tot:
    md+=[f"## {sec}: £{tot[sec]:.2f}","","| Item | Part | Qty | Unit | Line | Basis | Note |","|---|---|---|---|---|---|---|"]
    md+=[f"| {i} | {p} | {q} | {u:.2f} | {q*u:.2f} | {b} | {n} |" for s,i,p,q,u,b,n in rows if s==sec]
    md.append("")
md+=["## Totals","","| | £ |","|---|---|",f"| Subtotal ex VAT | {sub:.2f} |",f"| Contingency 15% | {cont:.2f} |",f"| Total ex VAT | {ex:.2f} |",f"| **Total inc 20% VAT** | **{inc:.2f}** |",f"| Headroom to £1500 | {1500-inc:.2f} |","",
f"Quoted share of subtotal: £{quoted:.2f} ({100*quoted/sub:.0f}%).","",
"Savings: self-machine head parts (−£84 inc VAT), hand assembly (−£72), drop Nucleo later (−£29). Upgrades: HOPG ZYB (+£120), lab Pt/Ir (+£144)."]
(here/"bom.md").write_text("\n".join(md)+"\n",encoding="utf-8")
print({k:round(v,2) for k,v in tot.items()}, "sub",round(sub,2),"inc",round(inc,2),"headroom",round(1500-inc,2),"quoted%",round(100*quoted/sub))
