import math
from svglib import *
from figs_math import F, reg

# Pythagorean
s=Svg(360,230)
A,B,C=(70,190),(230,190),(70,90)   # right angle at A
s.poly([A,B,C],INK,'#e8f0ff',2); s.rect(70,170,20,20,INK,'none',1.4)
s.text(150,208,'a = 4',12,BLUE); s.text(50,145,'b = 3',12,BLUE,'end'); s.text(165,128,'c = 5',12,RED,'start')
s.text(250,40,'a² + b² = c²',15,INK,'start',True); s.text(250,64,'16 + 9 = 25',13,GRAY,'start')
reg('us-pythagorean','A right triangle with legs 3 and 4 and hypotenuse 5, the right angle marked with a square. It shows the Pythagorean theorem a squared plus b squared equals c squared: 16 + 9 = 25.',s)

# special right triangles
s=Svg(360,200)
s.poly([(30,170),(130,170),(130,70)],INK,'#e8f0ff',2); s.rect(112,152,18,18,INK,'none',1.2)
s.text(80,188,'x',13,BLUE); s.text(142,125,'x',13,BLUE,'start'); s.text(70,115,'x√2',13,RED,'end'); s.text(48,162,'45°',11,GRAY); s.text(118,92,'45°',11,GRAY,'end'); s.text(80,30,'45°-45°-90°',13,INK,'middle',True)
s.poly([(210,170),(330,170),(210,62)],INK,'#e8f0ff',2); s.rect(210,152,18,18,INK,'none',1.2)
s.text(270,188,'x√3',13,BLUE); s.text(200,120,'x',13,BLUE,'end'); s.text(285,110,'2x',13,RED,'start'); s.text(300,164,'30°',11,GRAY,'end'); s.text(222,90,'60°',11,GRAY,'start'); s.text(270,30,'30°-60°-90°',13,INK,'middle',True)
reg('us-special-right-triangles','Two special right triangles. A 45-45-90 triangle has legs x, x and hypotenuse x times square root of 2. A 30-60-90 triangle has the short leg x opposite 30 degrees, the long leg x times square root of 3 opposite 60 degrees, and hypotenuse 2x.',s)

# SOH CAH TOA
s=Svg(360,220)
A,B,C=(60,180),(260,180),(260,60)
s.poly([A,B,C],INK,'#e8f0ff',2); s.rect(242,162,18,18,INK,'none',1.2); s.arc(60,180,38,0,31,RED,2)
s.text(105,172,'θ',15,RED); s.text(160,200,'adjacent',12,BLUE); s.text(274,125,'opposite',12,GREEN,'start'); s.text(140,110,'hypotenuse',12,ORANGE,'end')
s.text(290,58,'cos θ = adj/hyp',12,INK,'end') if False else None
s.text(20,30,'sin θ = opposite / hypotenuse',12,INK,'start'); s.text(20,48,'cos θ = adjacent / hypotenuse',12,INK,'start'); s.text(20,66,'tan θ = opposite / adjacent',12,INK,'start')
reg('us-sohcahtoa','A right triangle with an acute angle theta at the lower left. The side next to theta is the adjacent leg, the side across from theta is the opposite leg, and the longest side is the hypotenuse. sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent.',s)

# circle parts
s=Svg(360,240); cx,cy,r=150,125,80
s.circle(cx,cy,r,INK,'#e8f0ff',2); s.dot(cx,cy,INK,3); s.text(cx-2,cy+16,'O',12,INK)
s.line(cx,cy,cx+r*0.8,cy-r*0.6,BLUE,2); s.text(cx+48,cy-52,'radius',12,BLUE,'start')
s.line(cx-r,cy,cx+r,cy,GREEN,2); s.text(cx-r+4,cy+16,'diameter',12,GREEN,'start')
s.line(cx-60,cy+53,cx+60,cy+53,RED,2); s.text(cx,cy+72,'chord',12,RED)
s.line(cx-r*0.0,cy-r,cx+120,cy-r,ORANGE,2); s.line(cx+30,cy-110,cx+30,cy-60,PURPLE,2) if False else None
s.text(cx+100,cy-r-6,'tangent',12,ORANGE)
s.line(cx+r,cy-100,cx+r,cy+110,GRAY,1.4,'4,4') if False else None
s.line(cx+40,cy-150+20,cx+120,cy+60,PURPLE,2); s.text(cx+128,cy+66,'secant',12,PURPLE,'start')
reg('us-circle-parts','A circle with center O. Marked: a radius from the center to the circle, a diameter through the center, a chord joining two points of the circle, a tangent line touching the circle at one point (top) and a secant line cutting through it at two points.',s)

# inscribed angle
s=Svg(360,240); cx,cy,r=150,125,85
s.circle(cx,cy,r,INK,'none',2)
def P(a): return (cx+r*math.cos(math.radians(a)),cy-r*math.sin(math.radians(a)))
Aa,Bb,Cc=P(200),P(340),P(90)
s.line(*Aa,*Cc,BLUE,2); s.line(*Bb,*Cc,BLUE,2); s.line(cx,cy,*Aa,RED,2); s.line(cx,cy,*Bb,RED,2); s.dot(cx,cy,INK,3)
s.text(Aa[0]-12,Aa[1]+14,'A',13,INK); s.text(Bb[0]+12,Bb[1]+14,'B',13,INK); s.text(Cc[0],Cc[1]-8,'C',13,INK); s.text(cx,cy-8,'O',12,INK)
s.text(cx,Cc[1]+34,'40°',12,BLUE); s.text(cx,cy+34,'80°',12,RED)
s.text(290,60,'inscribed ∠ACB = 40°',12,BLUE,'end') if False else None
s.text(250,200,'inscribed angle =',12,INK,'start'); s.text(250,216,'½ central angle',12,INK,'start')
reg('us-inscribed-angle','A circle with points A, B and C on it. The central angle AOB at the center O measures 80 degrees and the inscribed angle ACB, which intercepts the same arc AB, measures 40 degrees: an inscribed angle is half of its central angle.',s)

# sector
s=Svg(360,220); cx,cy,r=90,115,75
s.circle(cx,cy,r,INK,'none',1.6); s.arc(cx,cy,r,0,70,BLUE,2,fill=BLUE); s.line(cx,cy,cx+r,cy,INK,2); s.line(cx,cy,*(cx+r*math.cos(math.radians(70)),cy-r*math.sin(math.radians(70))),INK,2)
s.text(cx+30,cy-10,'θ = 70°',12,INK,'start'); s.text(cx+r/2,cy+16,'r',13,INK)
s.text(190,70,'arc length',12,INK,'start',True); s.text(190,88,'= (θ/360) · 2πr',12,INK,'start'); s.text(190,120,'sector area',12,INK,'start',True); s.text(190,138,'= (θ/360) · πr²',12,INK,'start'); s.text(190,168,'(θ in degrees)',11,GRAY,'start')
reg('us-sector','A circle of radius r with a shaded sector whose central angle is 70 degrees. Arc length = (theta/360) times 2 pi r and sector area = (theta/360) times pi r squared.',s)

# solids
s=Svg(380,230)
s.ellipse(60,60,40,12,INK,'none',1.8); s.line(20,60,20,150,INK,1.8); s.line(100,60,100,150,INK,1.8); s.ellipse(60,150,40,12,INK,'none',1.8); s.line(60,60,100,60,RED,1.4,'4,3'); s.text(82,54,'r',11,RED); s.text(112,108,'h',12,BLUE,'start')
s.text(60,190,'Cylinder',12,INK,'middle',True); s.text(60,208,'V = πr²h',12,INK)
s.ellipse(190,150,40,12,INK,'none',1.8); s.line(150,150,190,40,INK,1.8); s.line(230,150,190,40,INK,1.8); s.line(190,150,190,40,BLUE,1.4,'4,3'); s.text(200,100,'h',12,BLUE,'start'); s.line(190,150,230,150,RED,1.4,'4,3'); s.text(212,166,'r',11,RED)
s.text(190,190,'Cone',12,INK,'middle',True); s.text(190,208,'V = ⅓πr²h',12,INK)
s.circle(310,95,52,INK,'none',1.8); s.ellipse(310,95,52,14,INK,'none',1.2,'4,3'); s.line(310,95,362,95,RED,1.4,'4,3'); s.text(338,90,'r',11,RED)
s.text(310,190,'Sphere',12,INK,'middle',True); s.text(310,208,'V = 4/3 πr³',12,INK)
reg('us-solids','Three solids with volume formulas: a cylinder (V = pi r squared h), a cone (V = one third pi r squared h) and a sphere (V = four thirds pi r cubed). The radius r and height h are marked.',s)

# parent functions
s=Svg(380,300)
def mini(ox,oy,f,name,lo=-2,hi=2,sc=26):
    s.rect(ox,oy,170,120,LIGHT,'none',1)
    cx,cy=ox+85,oy+60
    s.line(ox+8,cy,ox+162,cy,GRAY,1.2); s.line(cx,oy+8,cx,oy+112,GRAY,1.2)
    pts=[]
    for i in range(101):
        x=lo+(hi-lo)*i/100
        try: y=f(x)
        except Exception: continue
        if y is None or abs(y)>2.1: 
            if len(pts)>1: s.path(pts,BLUE,2.2)
            pts=[]; continue
        pts.append((cx+x*sc*1.4,cy-y*sc))
    if len(pts)>1: s.path(pts,BLUE,2.2)
    s.text(ox+85,oy+136,name,12,INK,'middle',True)
mini(5,10,lambda x:x,'y = x (linear)'); mini(195,10,lambda x:x*x/1.2,'y = x² (quadratic)')
mini(5,160,lambda x:abs(x),'y = |x| (absolute value)'); mini(195,160,lambda x:(1/x if abs(x)>0.05 else None),'y = 1/x (reciprocal)')
reg('us-parent-functions','Four parent function graphs: y = x is a straight line through the origin; y = x squared is a U-shaped parabola; y = |x| is a V shape; y = 1/x has two curved branches in quadrants I and III separated by asymptotes on both axes.',s)

# transformations
p=Plot(-5,6,-3,8,xstep=1,ystep=1)
p.curve(lambda x:x*x,GRAY,dash='5,4'); p.curve(lambda x:(x-2)**2+1,BLUE)
p.pt(0,0,'(0, 0)',GRAY,-6,14,'end'); p.pt(2,1,'vertex (2, 1)',BLUE,8,16)
p.tx(-3,6.2,'y = x²',GRAY,12,'middle'); p.tx(4.6,6.8,'y = (x − 2)² + 1',BLUE,12,'end')
reg('us-transformation-shift','The parent parabola y = x squared (dashed gray) and the transformed parabola y = (x - 2)^2 + 1 (blue). The graph is shifted right 2 units and up 1 unit, so the vertex moves from (0, 0) to (2, 1).',p)

# inverse
p=Plot(-1,6,-1,6,xstep=1,ystep=1)
p.seg(-1,-1,6,6,GRAY,1.6,'5,4'); p.curve(lambda x:math.sqrt(x) if x>=0 else None,RED); p.curve(lambda x:x*x,BLUE,x0=0,x1=2.45)
p.pt(1,1,None,INK); p.pt(4,2,'(4, 2)',RED,6,16); p.pt(2,4,'(2, 4)',BLUE,6,-6)
p.tx(5.5,5.0,'y = x',GRAY,11,'end'); p.tx(1.0,5.2,'f(x) = x²',BLUE,12,'middle'); p.tx(5.2,2.7,'f⁻¹(x) = √x',RED,12,'end')
reg('us-inverse','The graphs of f(x) = x squared (for x at least 0) and its inverse f^-1(x) = square root of x. They are mirror images across the dashed line y = x: the point (2, 4) on f matches (4, 2) on the inverse.',p)

# polynomial end behavior
p=Plot(-3,3,-6,6,xstep=1,ystep=2)
p.curve(lambda x:x**3-2*x,BLUE); p.tx(2.8,5.4,'y = x³ − 2x',BLUE,12,'end'); p.tx(-1.4,-4.8,'falls to the left',GRAY,11,'start'); p.tx(0.5,4.2,'rises to the right',GRAY,11,'start')
reg('us-cubic-end-behavior','Graph of the cubic y = x^3 - 2x. It has odd degree and a positive leading coefficient, so the left end falls toward negative infinity and the right end rises toward positive infinity. It crosses the x-axis three times.',p)

# rational
p=Plot(-6,8,-6,6,xstep=2,ystep=2)
p.seg(2,-6,2,6,RED,1.4,'5,4'); p.seg(-6,1,8,1,RED,1.4,'5,4')
f=lambda x:1+2/(x-2)
p.curve(f,BLUE,x0=-6,x1=1.65,n=200); p.curve(f,BLUE,x0=2.35,x1=8,n=200)
p.tx(2.2,5.3,'x = 2',RED,11,'start'); p.tx(7.8,1.6,'y = 1',RED,11,'end'); p.tx(-1,-2.6,'y = (x)/(x − 2)',BLUE,12,'middle') if False else None
p.tx(7.8,-5,'y = 1 + 2/(x − 2)',BLUE,12,'end')
reg('us-rational-asymptotes','Graph of the rational function y = 1 + 2/(x - 2). It has a vertical asymptote at x = 2 and a horizontal asymptote at y = 1 (both dashed red). The curve has two branches that approach but never touch the asymptotes.',p)

# exp & log
p=Plot(-3,7,-3,7,xstep=1,ystep=1)
p.seg(-3,-3,7,7,GRAY,1.4,'5,4'); p.curve(lambda x:2**x,BLUE,x1=2.9); p.curve(lambda x:math.log2(x) if x>0 else None,RED,x0=0.12,n=240)
p.pt(0,1,'(0, 1)',BLUE,6,-6); p.pt(1,0,'(1, 0)',RED,6,16)
p.tx(2.3,6.2,'y = 2ˣ',BLUE,12); p.tx(6.7,2.9,'y = log₂ x',RED,12,'end')
reg('us-exp-log','The graphs of y = 2^x (blue) and its inverse y = log base 2 of x (red), which are reflections of each other across the dashed line y = x. The exponential passes through (0, 1) and has the x-axis as asymptote; the logarithm passes through (1, 0) and has the y-axis as asymptote.',p)

# normal distribution
p=Plot(-4,4,-0.05,0.5,w=360,h=240,grid=False,ticks=False,xlabel='',ylabel='')
g=lambda x:math.exp(-x*x/2)/math.sqrt(2*math.pi)
p.curve(g,BLUE,n=200,w=2.6)
for k in (-3,-2,-1,0,1,2,3): p.seg(k,0,k,g(k),GRAY,1,'3,3'); p.tx(k,-0.04,{0:'μ',-1:'μ−σ',1:'μ+σ',-2:'μ−2σ',2:'μ+2σ',-3:'μ−3σ',3:'μ+3σ'}[k],INK,10)
p.tx(0,0.2,'68%',INK,13,'middle',True); p.tx(0,0.12,'95%',INK,12); p.tx(0,0.04,'99.7%',INK,11)
reg('us-normal-curve','A bell-shaped normal distribution curve centered at the mean mu, with vertical lines at one, two and three standard deviations (sigma) each side. About 68% of data lie within 1 sigma, 95% within 2 sigma and 99.7% within 3 sigma (the empirical rule).',p)

# unit circle
s=Svg(380,300); cx,cy,r=190,150,110
s.line(60,cy,320,cy,GRAY,1.2); s.line(cx,25,cx,275,GRAY,1.2); s.circle(cx,cy,r,INK,'none',2)
for a,l,off in [(0,'(1, 0)',(8,4)),(30,'(√3/2, 1/2)  30°',(6,-4)),(45,'(√2/2, √2/2)  45°',(6,-6)),(60,'(1/2, √3/2)  60°',(6,-8)),(90,'(0, 1)  90°',(8,-4)),(120,'120°',(-8,-8)),(135,'135°',(-8,-6)),(150,'150°',(-8,-4)),(180,'(−1, 0)  180°',(-8,-8)),(270,'(0, −1)  270°',(8,16))]:
    x=cx+r*math.cos(math.radians(a)); y=cy-r*math.sin(math.radians(a)); s.dot(x,y,RED,3.5)
    s.text(x+off[0],y+off[1],l,10,INK,'end' if off[0]<0 else 'start')
s.arc(cx,cy,24,0,45,BLUE,2); s.line(cx,cy,cx+r*math.cos(math.radians(45)),cy-r*math.sin(math.radians(45)),BLUE,1.6)
reg('us-unit-circle','The unit circle of radius 1 centered at the origin with key angles marked: 0 degrees (1, 0); 30 degrees (sqrt3/2, 1/2); 45 degrees (sqrt2/2, sqrt2/2); 60 degrees (1/2, sqrt3/2); 90 degrees (0, 1); 180 degrees (-1, 0); 270 degrees (0, -1). The x-coordinate of a point is cos of the angle and the y-coordinate is sin.',s)

# sine & cosine
p=Plot(0,2*math.pi+0.3,-1.6,1.6,w=380,h=240,xstep=math.pi/2,ystep=1,ticks=False,m=(30,14,26,14))
p.curve(math.sin,BLUE); p.curve(math.cos,RED)
for k,l in [(1,'π/2'),(2,'π'),(3,'3π/2'),(4,'2π')]: p.tx(k*math.pi/2,-0.2,l,GRAY,10)
p.tx(1.2,1.35,'y = sin x',BLUE,12,'start'); p.tx(3.6,1.35,'y = cos x',RED,12,'start')
p.tx(0,1.1,'1',GRAY,10,'end'); p.tx(0,-1.1,'−1',GRAY,10,'end')
reg('us-sine-cosine','Graphs of y = sin x (blue) and y = cos x (red) from 0 to 2 pi. Both oscillate between -1 and 1 with period 2 pi. Sine starts at 0 and cosine starts at 1; cosine is sine shifted left by pi/2.',p)

# tangent
p=Plot(-1.5*math.pi/1,1.5*math.pi,-5,5,w=380,h=240,xstep=math.pi/2,ystep=2,ticks=False,m=(20,14,26,14))
for k in (-1,1): p.seg(k*math.pi/2,-5,k*math.pi/2,5,RED,1.3,'5,4')
for lo,hi in [(-1.5*math.pi+0.1,-math.pi/2-0.2),(-math.pi/2+0.2,math.pi/2-0.2),(math.pi/2+0.2,1.5*math.pi-0.1)]: p.curve(math.tan,BLUE,x0=lo,x1=hi,n=120)
p.tx(math.pi/2+0.1,4.4,'x = π/2',RED,11,'start'); p.tx(-math.pi/2-0.1,4.4,'x = −π/2',RED,11,'end'); p.tx(2.6,-3.6,'y = tan x',BLUE,12,'start')
reg('us-tangent','Graph of y = tan x. It repeats every pi, passes through the origin, increases on each branch, and has vertical asymptotes at x = -pi/2 and x = pi/2 (dashed red) and every odd multiple of pi/2.',p)

# conics
p=Plot(-5,5,-5,5,xstep=1,ystep=1,ticks=False)
p.curve(lambda x:x*x/4-1,BLUE); p.seg(-5,-2,5,-2,GRAY,1.4,'5,4'); p.pt(0,0,'focus (0, 0)',RED,8,-4); p.tx(4.8,-2.5,'directrix y = −2',GRAY,11,'end'); p.tx(-4.8,4.4,'y = x²/4 − 1',BLUE,12,'start')
reg('us-parabola-focus','A parabola y = x^2/4 - 1 opening upward with vertex (0, -1), its focus at (0, 0) and its directrix the horizontal dashed line y = -2. Every point on the parabola is the same distance from the focus and from the directrix.',p)
