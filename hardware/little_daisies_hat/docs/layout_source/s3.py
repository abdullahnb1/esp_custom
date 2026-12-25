from lib import *
s=Spec();F='F.Cu';B='B.Cu';M='/motion/dc_motors/DC_'
# DC motor outputs, 0.5 mm
s.p(M+'B_P',B,'U6.12',(5.575,29.025),'J10.1')
s.p(M+'B_P',B,'U6.11',(4.925,29.675),'J10.1')
s.p(M+'B_N',B,'U6.8','U6.7')
s.p(M+'B_N',B,'U6.7',(4.865,32.275),'J10.2')
s.p(M+'A_N',B,'U6.6','U6.5')
s.p(M+'A_N',B,'U6.6',(7.9,32.925),(8.6,32.225));s.v(M+'A_N',8.6,32.225)
s.p(M+'A_N',F,(8.6,32.225),(6.9,33.925),(6.9,38.0),(5.26,39.64),'J15.2')
s.p(M+'A_P',B,'U6.2',(5.675,35.525),'J15.1')
s.p(M+'A_P',B,'U6.1',(5.025,36.175),'J15.1')
# 12 V via groups (In2 carries +12V from the shunt to every load)
for x in (17.3,18.5,19.7,20.9): s.v('+12V',x,36.7)
for x in (17.35,20.6): s.v('+12V',x,37.6)
for x in (11.1,12.3,13.5): s.v('+12V',x,27.4)
for x in (49.7,50.6):
    for y in (27.5,28.4,29.3): s.v('+12V',x,y)
for x in (46.7,47.6,48.5,49.4): s.v('+12V',x,19.05)
for x in (61.2,62.1,63.0): s.v('+12V',x,38.1)
for x in (62.2,63.1,64.0): s.v('+12V',x,42.05)
for y in (41.3,42.1,42.9): s.v('+12V',67.95,y)
for y in (41.8,42.7): s.v('+12V',74.45,y)
for x in (74.1,76.0): s.v('+12V',x,38.62)
# +5V
for y in (36.0,36.85,37.7): s.v('+5V',25.65,y)
for y in (28.0,29.2,30.4,31.6): s.v('+5V',81.4,y)
for x in (40.9,41.7): s.v('+5V',x,53.9)
# +3V3 after the shunt
for x in (22.1,23.0): s.v('+3V3',x,47.55)
# buck feedback, sensed at the output capacitor
s.p('+5V_BUCK',B,'U4.4',(36.3,27.2),(36.0,27.5),('C25.1',0,.07))
s.p('+5V_BUCK',B,'C25.1',(29.45,29.3))
# regulator supply of U8
s.v('+12V',60.95,10.05)
s.p('+12V',B,(61.6,10.6),(61.6,12.3))
s.p('+12V',B,'R30.1',(61.9,10.825));s.p('+12V',B,(60.95,10.05),(61.9,10.05))
s.p('+12V',B,'U8.17','U8.18')
s.p('+12V',B,(62.5,10.7),(62.8,11.0),'U8.20')
s.v('+12V',58.25,13.4);s.p('+12V',B,(58.25,13.4),'U8.15')   # right of the EXT_SPI lines
# ground and heat vias
G='GND'
# U4 heat vias stand so that the OLED lines pass between them (x 35.0 to 36.1, y 13.5 to 14.6)
for y in (11.4,13.4,15.4,17.4): s.v(G,34.45,y)
for x in (36.65,38.3):
    for y in (11.0,12.6,15.4,17.4,19.2): s.v(G,x,y)
for y in (11.2,12.0,15.4,17.4,19.2): s.v(G,42.6,y)
for y in (15.4,17.4,19.2): s.v(G,40.0,y)
for x in (70.0,71.2,72.55):
    for y in (35.5,36.3,37.1): s.v(G,x,y)
s.v(G,72.55,34.7)
for x,y in ((60.6,13.8),(62.4,13.8),(61.5,14.7),(60.55,15.65),(62.4,15.6)): s.v(G,x,y)
for x,y in ((23.35,41.9),(23.35,43.0),(24.35,42.95)): s.v(G,x,y)
for y in (22.75,23.55,24.35,25.15): s.v(G,51.45,y)   # gate for the stepper bus at y 21.0 to 22.1
for x in (60.5,61.7,62.9): s.v(G,x,26.8)
for x in (54.2,55.4,56.6): s.v(G,x,19.1)
s.save('s3.json')
