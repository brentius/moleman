"""STM envelope model in mm. Run with Python to write the local interactive 3D view."""
from pathlib import Path
from itertools import product
from math import cos, sin, pi
import json

root = Path(__file__).resolve().parents[1]
parts = []
def box(name, center, size, color, group):
    parts.append(["box", name, center, size, color, group])
def line(name, points, color, group):
    parts.append(["line", name, points, [], color, group])

frame = "#8296a8"
# The bench is z=0. Top rails carry four vertically aligned spring eyes.
for x in (-100, 100):
    for y in (-100, 100):
        box("Upright", [x,y,120], [20,20,200], frame, "Frame")
for z in (10, 230):
    for y in (-100, 100):
        box("Frame rail", [0,y,z], [220,20,20], frame, "Frame")
    for x in (-100, 100):
        box("Side rail", [x,0,z], [20,180,20], frame, "Frame")
for y in (-70, 70):
    box("Spring crossbar", [0,y,230], [180,20,20], frame, "Frame")

box("Aluminium cradle", [0,0,52], [160,160,4], "#a3b4bc", "Cradle")
for x, y in product((-70, 70), repeat=2):
    box("Lower eye bracket", [x,y,57], [8,8,6], "#a0967e", "Cradle")
    points = [[x,y,60]]
    for j in range(361):
        phase = 2*pi*j/24
        points.append([x+4*cos(phase), y+4*sin(phase), 66+148*j/360])
    points.append([x,y,220])
    line("Extension spring", points, "#cb9152", "Springs")

# Opposed brackets represent adjustable magnet locations below the cradle.
for x in (-70,70):
    box("Fixed magnet bracket", [x,-76,10], [16,28,6], frame, "Frame")
    box("Magnet support", [x,-68,27], [12,12,28], frame, "Frame")
    box("Damper magnet", [x,-68,43], [12,12,4], "#b39372", "Frame")

base = 54
for i in range(3):
    group = f"Plate {i+1}"
    for j in range(3):
        angle = 2*pi*j/3
        box("FKM pad", [48*cos(angle),48*sin(angle),base+1.5],
            [8,5,3], "#394950", group)
    parts.append(["cylinder", "Steel disc", [0,0,base+3+6.35],
                  [127,12.7], "#88959f", group])
    base += 15.7
def head(n,x,y,z,l,w,h,c):
    box(n,[x,y,base+z],[l,w,h],c,"Head")
# Base 52 (X) x 50: extended 2 mm at the back for the TIA cap (2026-12-03).
head("Common base",-1,0,4,52,50,8,"#96a6b3")
# Scanner block resized 2026-12-03 for the Alexander disc (no longer OpenSTM's 10 x 24 x 36).
# 12 (X) x 40 (Y) x 38 (Z); disc axis 19 mm above the block bottom = base+27.
head("Scanner block",-16,0,27,12,40,38,"#7996a3")
# TIA board 32 x 12 x 1 screwed flat on the back face across the 17 mm bore (option C, 2026-12-03), GND side to the block,
# 4 x M2. Viewed from behind, board x -> world y = 16 - x, board y -> world z = 27 + 6 - y. Tip lead wraps round the +Y side.
head("TIA board on back face",-22.5,0,27,1,32,12,"#286c60")
head("TIA IC (SOIC-8)",-23.875,5.95,26.05,1.75,3.9,4.9,"#272e38")
head("Preamp cover",-24.25,0,27,4.5,36,20,"#8a9aa6")
line("Tip lead (wraps round block)",[[-9.6,8,base+27],[-9.6,15.5,base+27],[-9.6,20.3,base+27],[-22.3,20.3,base+27],[-22.3,16.3,base+26.7],[-23.1,10.8,base+26.7]],"#e28139","Head")
# ~24 mm buzzer glued between two 30 mm OD washers (Alexander guide), stack located in a 1 mm recess.
def washer(name, xc):
    # Drawn as edge circles (OD 30, ID 17, both faces) so the disc and tip stay visible.
    for x in (xc-1.4, xc+1.4):
        for r in (15, 8.5):
            line(name, [[x, r*cos(2*pi*k/48), base+27+r*sin(2*pi*k/48)] for k in range(49)], "#7d878d", "Head")
washer("Rear washer 30/17", -9.6)
parts.append(["disc","Piezo disc ~24 mm",[-7.95,0,base+27],[24,0.5],"#c6a96b","Head"])
washer("Front washer 30/17", -6.3)
# Insulating tube standoff on the disc centre; IC-socket pin; 2 mm exposed Pt tip.
parts.append(["disc","Tube standoff",[-6.15,0,base+27],[3,3.1],"#d9d4c7","Head"])
head("IC-socket pin mouth",-4.85,0,27,0.5,1.4,1.4,"#c5ccc7")
line("Pt tip",[[-4.6,0,base+27],[-2.6,0,base+27]],"#e28139","Head")
# Coarse stage raised 5 mm to keep the sample on the new tip axis.
head("Coarse stage base",9,0,15,26,20,4,"#5e747f")
head("Linear slide",11,0,19,15,7,4,"#698893")
head("Sled table",11,0,23,15,10,4,"#91a6ac")
head("Parked sample cassette",4.65,0,30,2.5,10,10,"#2c9687")
head("Coarse piezo envelope",17,7,18,5,2,2,"#c6a96b")
# Separate lid, floor and walls allow a cutaway of the fixed controller.
box("Enclosure lid", [-195,0,85], [130,155,2], "#57778d", "Lid")
box("Enclosure floor", [-195,0,1], [130,155,2], "#778995", "Tray")
for x in (-259,-131):
    box("Side wall", [x,0,43], [2,155,82], "#57778d", "Walls")
for y in (-76.5,76.5):
    box("End wall", [-195,y,43], [126,2,82], "#57778d", "Walls")

# Main board on 8 mm spacers above the floor (+X faces the head).
box("Main board", [-195,0,10.8], [120,144,1.6], "#4f7d6c", "Boards")
for dx,dy in product((-1,1), repeat=2):
    box("Board spacer", [-195+dx*56,dy*68,6], [4,4,8], "#a49778", "Tray")
# Functional zones on the main board, drawn as thin overlays.
for name,x,y,length,width,color in [
    ("Readout zone: receiver, filter, ADC", -156,-42,38,56,"#5fb38f"),
    ("Drive zone: DACs, electrodes, bias, coarse", -168,30,58,76,"#c0868a"),
    ("MCU and USB zone", -229,0,48,140,"#6f9cc4"),
]:
    box(name, [x,y,11.7], [length,width,0.2], color, "Boards")
# PSU board stacked 11 mm above the MCU zone on M3 standoffs and a 2x8 header pair.
box("PSU board", [-229,38,23.4], [48,56,1.6], "#bf935b", "Boards")
for dx,dy in product((-1,1), repeat=2):
    box("Stack standoff", [-229+dx*20,38+dy*24,17.1], [4,4,11], "#a49778", "Boards")
box("Stacking header pair", [-229,12,17.1], [20,5,11], "#2b2f33", "Boards")
line("Compliant harness", [[-130,12,66],[-115,16,65],[-100,20,38],
     [-88,20,42],[-86,18,92],[-68,15,107],[-45,12,106],[-25,8,base+10]],
     "#529c92","Harness")

template=Path(__file__).with_suffix(".html.in").read_text(encoding="utf-8")
output=root/"BOTS/DESIGN/stm-3d.html"
output.parent.mkdir(parents=True,exist_ok=True)
output.write_text(template.replace("/*ASSEMBLY*/",json.dumps(parts)),encoding="utf-8",newline="\n")
