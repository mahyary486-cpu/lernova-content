import math
from svglib import *
from figs2 import F, reg

# distance-time and speed-time
s=Svg(380,230)
for ox,title in [(10,'Distance–time'),(200,'Speed–time')]:
    s.line(ox+30,190,ox+165,190,INK,1.6,arrow=True); s.line(ox+30,190,ox+30,45,INK,1.6,arrow=True)
    s.text(ox+98,25,title,12,INK,'middle',True); s.text(ox+165,208,'time',11,GRAY,'end'); s.text(ox+36,52,'distance' if ox<100 else 'speed',11,GRAY,'start')
s.path([(40,190),(80,130),(110,130),(170,60)],BLUE,2.6); s.text(60,115,'steady speed',10,BLUE,'end'); s.text(100,148,'at rest',10,GRAY); s.text(150,45+30,'faster',10,BLUE,'end') if False else None
s.path([(230,190),(300,80),(340,80),(370,150)],RED,2.6); s.text(262,120,'speeding up',10,RED,'end'); s.text(320,70,'constant speed',10,RED); s.text(372,170,'slowing',10,RED,'end')
reg('us-motion-graphs','Two motion graphs. Distance-time: a rising line (steady speed), a flat segment (at rest) and a steeper rising line (faster); the slope equals speed. Speed-time: a rising line (speeding up, slope = acceleration), a flat line (constant speed) and a falling line (slowing down).',s)

# projectile
p=Plot(0,10,0,3.6,w=380,h=220,grid=False,ticks=False,xlabel='x',ylabel='y',m=(20,14,24,14))
p.curve(lambda x:x*(10-x)*0.144,BLUE,w=2.6)
p.seg(0,0,2.2,1.9,GREEN,2,arrow=True) if False else None
p.pt(5,3.6,'highest point: vy = 0',RED,0,-8,'middle') if False else None
p.pt(5,3.6,None,RED); p.tx(5,3.3,'top: vertical speed = 0',RED,11)
p.pt(0,0,None,INK); p.pt(10,0,None,INK); p.tx(5,0.3,'range R',GRAY,11)
p.seg(0,0,2,2.0,GREEN,2,arrow=True); p.tx(2.8,1.0,'v₀ at angle θ',GREEN,11,'start')
reg('us-projectile','The parabolic path of a projectile launched from the ground at speed v0 and angle theta. The horizontal velocity stays constant; the vertical velocity is zero at the highest point; the horizontal distance landed from the start is the range R.',p)

# vector components
p=Plot(-0.5,6,-0.5,5,w=360,h=240,grid=False,ticks=False)
p.seg(0,0,4.5,3.4,BLUE,3,arrow=True); p.seg(0,0,4.5,0,GREEN,2.4,arrow=True); p.seg(4.5,0,4.5,3.4,ORANGE,2.4,arrow=True)
p.seg(4.5,0,4.5,3.4,ORANGE,0,None)
p.tx(2,2.3,'v',BLUE,15,'end',True); p.tx(2.2,-0.4,'vx = v cos θ',GREEN,12); p.tx(4.7,1.7,'vy = v sin θ',ORANGE,12,'start')
p.tx(0.9,0.3,'θ',RED,14,'start')
reg('us-vector-components','A vector v at angle theta above the horizontal split into a horizontal component vx = v cos(theta) and a vertical component vy = v sin(theta), which form a right triangle with v as hypotenuse.',p)

# free body diagram
s=Svg(360,240); cx,cy=180,120
s.rect(cx-30,cy-22,60,44,INK,'#e8f0ff',2)
s.line(cx,cy-22,cx,38,GREEN,2.6,arrow=True); s.text(cx+8,48,'N (normal)',12,GREEN,'start')
s.line(cx,cy+22,cx,205,RED,2.6,arrow=True); s.text(cx+8,200,'W = mg',12,RED,'start')
s.line(cx+30,cy,310,cy,BLUE,2.6,arrow=True); s.text(300,cy-8,'F applied',12,BLUE,'end')
s.line(cx-30,cy,60,cy,ORANGE,2.6,arrow=True); s.text(70,cy-8,'friction f',12,ORANGE,'start')
reg('us-free-body','A free-body diagram of a box on a surface with four arrows from its center: the normal force N upward, the weight W = mg downward, an applied force F to the right and friction f to the left.',s)

# incline
s=Svg(360,240)
s.poly([(40,200),(320,200),(320,70)],INK,'#f2f4f7',2); s.arc(40,200,48,0,26,RED,2); s.text(98,193,'θ',14,RED)
# box on incline center around (190,138)
ang=math.atan2(130,280)
bx,by=180,200-130*(180-40)/280
ux,uy=math.cos(ang),-math.sin(ang); nx,ny=math.sin(ang),math.cos(ang)  # along slope up, normal outward(up-left)
nx,ny=-math.sin(ang),-math.cos(ang)
def Q(a,b): return (bx+a*ux+b*nx*-1*-1, by+a*uy+b*ny)
s.poly([Q(-22,0),Q(22,0),Q(22,36),Q(-22,36)],INK,'#e8f0ff',1.8)
c=Q(0,18)
s.line(c[0],c[1],c[0],c[1]+70,RED,2.4,arrow=True); s.text(c[0]+6,c[1]+84,'mg',12,RED,'start')
s.line(c[0],c[1],c[0]+nx*70,c[1]+ny*70,GREEN,2.4,arrow=True); s.text(c[0]+nx*70-6,c[1]+ny*70-4,'N',12,GREEN,'end')
s.line(c[0],c[1],c[0]-ux*70,c[1]-uy*70,BLUE,2.4,arrow=True) if False else None
s.line(c[0],c[1],c[0]+ux*-60,c[1]+uy*-60,ORANGE,2.4,arrow=True); s.text(c[0]-ux*60-4,c[1]-uy*60+16,'friction f',11,ORANGE,'end')
s.text(350,226,'along slope: mg sin θ    perpendicular: N = mg cos θ',11,INK,'end')
reg('us-inclined-plane','A box on a ramp inclined at angle theta. Forces: weight mg straight down, the normal force N perpendicular to the ramp, and friction f along the ramp pointing up the slope. The weight splits into mg sin(theta) along the ramp and mg cos(theta) perpendicular to it.',s)

# circuits
s=Svg(380,250)
def res(x,y,w=40,h=14,v=False):
    if v: s.rect(x-h/2,y,h,w,INK,'#fff',1.8)
    else: s.rect(x,y-h/2,w,h,INK,'#fff',1.8)
s.text(95,24,'Series',13,INK,'middle',True)
s.line(30,60,30,200,INK,2); s.line(30,60,60,60,INK,2); res(60,60); s.line(100,60,120,60,INK,2); res(120,60); s.line(160,60,170,60,INK,2); s.line(170,60,170,200,INK,2); s.line(30,200,170,200,INK,2)
s.line(22,120,38,120,INK,3) ; s.line(26,132,34,132,INK,3); s.text(80,52,'R₁',11,INK); s.text(140,52,'R₂',11,INK); s.text(100,230,'R = R₁ + R₂',12,BLUE)
s.text(285,24,'Parallel',13,INK,'middle',True)
s.line(220,60,220,200,INK,2); s.line(220,200,350,200,INK,2); s.line(220,60,350,60,INK,2) if False else None
s.line(220,90,250,90,INK,2); res(250,90); s.line(290,90,350,90,INK,2)
s.line(220,170,250,170,INK,2); res(250,170); s.line(290,170,350,170,INK,2); s.line(350,90,350,170,INK,2); s.line(220,90,220,170,INK,2)
s.line(212,130,228,130,INK,3); s.line(216,142,224,142,INK,3) if False else None
s.text(270,80,'R₁',11,INK); s.text(270,160,'R₂',11,INK); s.text(285,230,'1/R = 1/R₁ + 1/R₂',12,BLUE)
reg('us-circuits','Two circuit diagrams with a battery and two resistors R1 and R2. In the series circuit the resistors are in one loop and the total resistance is R = R1 + R2. In the parallel circuit the resistors are on separate branches and 1/R = 1/R1 + 1/R2.',s)

# converging lens ray diagram
s=Svg(380,230); cy=115
s.line(20,cy,360,cy,GRAY,1.4); s.line(190,30,190,200,INK,2.4); s.text(190,24,'lens',11,INK)
s.dot(130,cy,RED,3); s.dot(250,cy,RED,3); s.text(130,cy+16,'F',12,RED); s.text(250,cy+16,'F',12,RED)
s.line(60,cy,60,60,BLUE,3,arrow=False) ; s.line(60,60,60,cy,BLUE,3,arrow=True) if False else None
s.line(60,60,190,60,GREEN,1.8); s.line(190,60,330,170,GREEN,1.8,arrow=True)
s.line(60,60,190,cy+0,ORANGE,0.01) if False else None
s.line(60,60,190,cy+(cy-60)*(190-60)/(60-190)*-1*0+0,ORANGE,0.01) if False else None
s.line(60,60,60,cy,BLUE,3); s.text(60,50,'object',11,BLUE)
# ray through center
s.line(60,60,330,170,ORANGE,1.8,arrow=True)
s.line(330,170,330,cy,RED,3); s.text(335,185,'image',11,RED,'start')
s.text(190,218,'1/f = 1/d₀ + 1/dᵢ',12,INK)
reg('us-lens-rays','A ray diagram for a converging lens. An object arrow stands left of the lens beyond the focal point F. One ray travels parallel to the axis and refracts through the far focal point; another ray passes straight through the center of the lens. They meet to form an inverted real image on the right. Thin lens equation: 1/f = 1/d_o + 1/d_i.',s)

# electric field lines
s=Svg(380,220)
for cx,sign,col in [(100,'+',RED),(280,'−',BLUE)]:
    s.circle(cx,110,14,col,col,1.6,op=0.2); s.text(cx,115,sign,16,col,'middle',True)
    for k in range(8):
        a=k*math.pi/4; x1=cx+16*math.cos(a); y1=110+16*math.sin(a); x2=cx+70*math.cos(a); y2=110+70*math.sin(a)
        if sign=='+': s.line(x1,y1,x2,y2,GRAY,1.6,arrow=True)
        else: s.line(x2,y2,x1,y1,GRAY,1.6,arrow=True)
s.text(100,205,'positive charge: field points out',11,INK); s.text(280,205,'negative charge: field points in',11,INK)
reg('us-electric-field','Electric field lines around two point charges. Around a positive charge the lines point radially outward. Around a negative charge the lines point radially inward. Lines are closest together where the field is strongest.',s)

# wave
p=Plot(0,4*math.pi,-1.5,1.5,w=380,h=210,grid=False,ticks=False,xlabel='distance',ylabel='',m=(20,14,24,14))
p.curve(math.sin,BLUE,w=2.6)
p.seg(math.pi/2,0,math.pi/2,1,RED,1.8); p.tx(math.pi/2+0.1,0.45,'amplitude',RED,11,'start')
p.seg(math.pi/2,1.25,math.pi/2+2*math.pi,1.25,GREEN,1.8); p.tx(math.pi/2+math.pi,1.4,'wavelength λ',GREEN,11)
p.tx(10.3,-1.2,'v = f λ',INK,12,'start',True)
reg('us-wave-properties','A transverse sine wave with the amplitude (maximum displacement from the middle line) marked as a vertical red segment and the wavelength (distance between two successive crests) marked as a horizontal green segment. Wave speed v = frequency f times wavelength lambda.',p)

# Pascal hydraulic
s=Svg(380,230)
s.rect(40,110,300,40,INK,'#d8e9ff',2); s.rect(60,50,50,60,INK,'#d8e9ff',2); s.rect(260,80,70,30,INK,'#d8e9ff',2) if False else None
s.rect(285,50,50,60,INK,'#ffffff',0.01) if False else None
s.rect(50,60,40,50,INK,'#d8e9ff',1.8); s.rect(255,90,70,20,INK,'#d8e9ff',1.8) 
s.line(70,20,70,60,RED,2.6,arrow=True); s.text(80,36,'F₁',12,RED,'start'); s.text(70,180,'small area A₁',11,INK)
s.line(290,40,290,90,GREEN,0.1)
s.line(290,120,290,60,GREEN,2.6,arrow=True) if False else None
s.line(290,88,290,36,GREEN,2.6,arrow=True); s.text(300,50,'F₂ (bigger)',12,GREEN,'start'); s.text(290,180,'large area A₂',11,INK)
s.text(190,210,'F₁/A₁ = F₂/A₂',13,BLUE,'middle',True)
reg('us-hydraulic-press','A hydraulic press: a small piston with area A1 pushed by force F1 and a large piston with area A2 producing a bigger force F2, connected by a liquid-filled tube. Pressure is transmitted equally, so F1/A1 = F2/A2.',s)

# heating curve
p=Plot(0,10,0,10,w=380,h=240,grid=False,ticks=False,xlabel='heat added',ylabel='temperature',m=(24,14,26,14))
p.path([(p.X(0),p.Y(1)),(p.X(1.5),p.Y(3)),(p.X(3.5),p.Y(3)),(p.X(5.5),p.Y(7)),(p.X(8),p.Y(7)),(p.X(9.5),p.Y(9))],BLUE,2.8)
for x,y,l in [(0.6,2.4,'solid'),(2.5,3.6,'melting'),(4.2,5.4,'liquid'),(6.8,7.6,'boiling'),(8.8,8.6,'gas')]: p.tx(x,y,l,INK,11)
p.tx(1.0,3.2,'0 °C',GRAY,10,'end') if False else None
reg('us-heating-curve','A heating curve with temperature on the vertical axis and heat added on the horizontal axis. The line rises while the substance is a solid, goes flat during melting, rises again as a liquid, goes flat during boiling, then rises as a gas. During the flat parts the added heat changes the state, not the temperature.',p)

# Boyle's law
p=Plot(0,10,0,10,w=360,h=240,grid=False,ticks=False,xlabel='V',ylabel='P',m=(24,14,26,14))
p.curve(lambda x:12/x if x>0.9 else None,BLUE,x0=1.0,n=200); p.tx(8.4,2.6,'PV = constant',BLUE,12,'end'); p.tx(5,8,'Boyle\'s law (constant T)',INK,12,'middle',True)
reg('us-boyle-law','Boyle law graph: pressure P on the vertical axis against volume V on the horizontal axis at constant temperature is a curve that falls as volume rises (an inverse relationship), so P times V stays constant.',p)

# energy profile
p=Plot(0,10,0,10,w=380,h=240,grid=False,ticks=False,xlabel='reaction progress',ylabel='energy',m=(24,14,26,14))
f=lambda x:2.5+5.5*math.exp(-((x-4)**2)/1.2)-2.0*(1/(1+math.exp(-(x-6))))
p.curve(f,BLUE,n=200,w=2.8)
p.tx(0.5,3.0,'reactants',INK,11,'start'); p.tx(9.7,2.6,'products',INK,11,'end'); p.seg(1,2.5,4,8,RED,1.4,'4,3') if False else None
p.seg(0.8,2.5,0.8,8.0,RED,2,None,arrow=True); p.tx(1.0,5.3,'Ea',RED,13,'start',True); p.seg(8.2,2.5,8.2,0.55,GREEN,2,arrow=True); p.tx(8.4,1.9,'ΔH',GREEN,13,'start',True)
reg('us-energy-profile','A reaction energy profile. Energy rises from the reactants up to a peak (the transition state) and then falls to the products. The height from reactants to the peak is the activation energy Ea; the difference between reactants and products is delta H. Here the products are lower, so the reaction is exothermic.',p)

# titration curve
p=Plot(0,10,0,14,w=380,h=240,grid=False,ticks=False,xlabel='base added (mL)',ylabel='pH',m=(24,14,26,14))
p.curve(lambda x:7+3.2*math.tan((x-5)*0.28) if abs(x-5)<4.9 else None,BLUE,n=300,w=2.8); 
p.seg(0,7,10,7,GRAY,1.2,'4,4'); p.pt(5,7,'equivalence point (pH 7)',RED,8,18)
reg('us-titration-curve','A titration curve of a strong acid with a strong base. The pH stays low, then rises very steeply near the equivalence point at pH 7 and levels off at a high pH as excess base is added.',p)

# Bohr atom
s=Svg(320,240); cx,cy=160,120
s.circle(cx,cy,16,RED,'#ffd9dc',1.6); s.text(cx,cy+5,'p⁺ n',11,INK)
for r,n in [(45,2),(75,4),(105,3)]:
    s.circle(cx,cy,r,GRAY,'none',1.4)
    for k in range(n): a=k*2*math.pi/n+r/50; s.dot(cx+r*math.cos(a),cy+r*math.sin(a),BLUE,5)
s.text(cx,24,'electron shells',12,INK,'middle',True)
reg('us-atom-model','A Bohr-style model of an atom: a small nucleus of protons and neutrons in the middle, with electrons shown as dots on three circular shells around it. The innermost shell holds up to 2 electrons and the next up to 8.',s)

# galvanic cell
s=Svg(380,240)
s.rect(30,110,130,100,INK,'#e3f2ff',1.8); s.rect(220,110,130,100,INK,'#fff2dd',1.8)
s.rect(80,60,22,120,INK,'#c9ced4',1.6); s.rect(270,60,22,120,INK,'#e4a76a',1.6)
s.text(91,52,'Zn',13,INK,'middle',True); s.text(281,52,'Cu',13,INK,'middle',True)
s.path([(91,60),(91,30),(281,30),(281,60)],INK,1.8); s.text(186,22,'e⁻ flow →',11,GREEN)
s.path([(130,110),(130,92),(250,92),(250,110)],GRAY,6); s.text(190,88,'salt bridge',11,GRAY)
s.text(95,205,'anode (−) oxidation',11,RED); s.text(285,205,'cathode (+) reduction',11,BLUE); s.text(95,226,'Zn²⁺',11,INK) if False else None
reg('us-galvanic-cell','A galvanic cell: a zinc electrode in a zinc solution on the left (anode, oxidation) and a copper electrode in a copper solution on the right (cathode, reduction). A wire carries electrons from zinc to copper and a salt bridge joins the two solutions.',s)
