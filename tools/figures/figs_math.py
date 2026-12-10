import math
from svglib import *
F={}   # id -> (alt, svg)
def reg(i,alt,s): F[i]=(alt,s.done())

# ---- algebra / functions
p=Plot(-1,7,-1,7,xstep=1,ystep=1); p.seg(-1,-0.5,7,3.5,BLUE)
p.pt(1,0,'(1, 0)',RED,6,16); p.pt(5,2,'(5, 2)',RED,-4,-8,'end')
p.seg(1,0,5,0,GREEN,2,'5,4'); p.seg(5,0,5,2,ORANGE,2,'5,4')
p.tx(3,-0.45,'run = 4',GREEN); p.tx(5.9,1,'rise = 2',ORANGE)
reg('us-slope-rise-run','Graph of a straight line through (1, 0) and (5, 2). A horizontal run of 4 and a vertical rise of 2 are marked, so the slope is rise/run = 2/4 = 1/2.',p)

p=Plot(-4,5,-3,7,xstep=1,ystep=1); p.curve(lambda x:2*x+1,BLUE)
p.pt(0,1,'y-intercept (0, 1)',RED,8,-6); p.pt(-0.5,0,'x-intercept (-0.5, 0)',GREEN,-6,16,'end')
p.tx(3.2,5.6,'y = 2x + 1',BLUE,13,'middle',True)
reg('us-slope-intercept','Graph of the line y = 2x + 1. It crosses the y-axis at (0, 1) and the x-axis at (-0.5, 0). The slope is 2: up 2 for every 1 to the right.',p)

p=Plot(-5,5,-4,6,xstep=1,ystep=1)
p.curve(lambda x:0.5*x+1,BLUE); p.curve(lambda x:0.5*x-2,BLUE); p.curve(lambda x:-2*x+1,RED)
p.tx(-3.2,-1.6,'y = x/2 - 2',BLUE,11); p.tx(-3.5,3.2,'y = x/2 + 1 (parallel)',BLUE,11,'start')
p.tx(1.9,-1.8,'y = -2x + 1',RED,11,'start')
reg('us-parallel-perpendicular','Three lines. y = x/2 + 1 and y = x/2 - 2 are parallel because both have slope 1/2. The line y = -2x + 1 has slope -2, the negative reciprocal of 1/2, so it is perpendicular to both.',p)

p=Plot(-1,7,-1,7); p.curve(lambda x:-x+5,BLUE); p.curve(lambda x:x-1,RED)
p.pt(3,2,'(3, 2)',GREEN,8,-8); p.tx(1,4.7,'x + y = 5',BLUE,12,'start'); p.tx(5.9,5.6,'y = x - 1',RED,12,'end')
reg('us-system-graph','Two lines, x + y = 5 and y = x - 1, drawn on the same coordinate plane. They cross at the point (3, 2), which is the solution of the system.',p)

p=Plot(-1,7,-1,7); p.poly([(p.X(x),p.Y(y)) for x,y in [(-1,6),(6,-1),(7,-1),(7,7),(-1,7)]],c=BLUE,fill=BLUE,w=0,op=0.18)
p.curve(lambda x:5-x,BLUE,dash='6,4')
p.tx(6.8,6.3,'x + y > 5: shaded side',BLUE,11,'end')
reg('us-inequality-region','The line x + y = 5 drawn dashed, because points on the line are not included. The region above and to the right of the line, which does not contain the origin, is shaded: it is the solution of x + y > 5.',p)

p=Plot(-3,4,-1,9,xstep=1,ystep=1)
p.curve(lambda x:2**x,GREEN); p.curve(lambda x:(0.5)**x,RED)
p.tx(2.7,7.4,'growth: y = 2^x',GREEN,12,'end'); p.tx(-2.9,7.4,'decay: y = (1/2)^x',RED,12,'start')
p.pt(0,1,'(0, 1)',INK,8,-8)
reg('us-exp-growth-decay','Two exponential graphs. y = 2^x rises faster and faster (growth, base greater than 1). y = (1/2)^x falls toward the x-axis (decay, base between 0 and 1). Both pass through (0, 1).',p)

p=Plot(-4,4,-3,9,xstep=1,ystep=1); p.curve(lambda x:x*x-1,BLUE)
p.pt(0,-1,'vertex (0, -1)',RED,8,16); p.seg(0,-3,0,9,GRAY,1.4,'5,4')
p.pt(-1,0,None,GREEN); p.pt(1,0,None,GREEN); p.tx(2.4,0.7,'roots x = -1, 1',GREEN,11); p.tx(0.9,8.2,'axis x = 0',GRAY,11,'start')
reg('us-parabola-vertex','Graph of the parabola y = x^2 - 1. The vertex is (0, -1), the axis of symmetry is the dashed line x = 0, and the x-intercepts (roots) are x = -1 and x = 1.',p)

p=Plot(-3,3,-2,5,w=360,h=230,xstep=1,ystep=1,ticks=False)
p.curve(lambda x:x*x-1,BLUE); p.curve(lambda x:x*x+1,RED,x0=-2,x1=2) ;p.curve(lambda x:x*x,GREEN)
p.tx(-1.9,4.3,'D > 0: two roots',BLUE,11,'start'); p.tx(0.3,0.5,'D = 0: one root',GREEN,11,'start'); p.tx(-0.1,2.6,'D < 0: no real roots',RED,11,'middle')
reg('us-discriminant','Three parabolas that all open upward. One crosses the x-axis twice (discriminant D greater than 0, two real roots), one touches the x-axis once (D = 0, one root) and one stays above the axis (D less than 0, no real roots).',p)

# box plot
s=Svg(360,150)
ax=40; sc=(320)/50
def bx(v): return ax+(v-0)*sc*0.98
s.line(bx(0),110,bx(50),110,INK,1.4)
for v in range(0,51,10): s.line(bx(v),106,bx(v),114,INK,1.4); s.text(bx(v),128,str(v),11,GRAY)
for a,b in [(5,15),(35,45)]: s.line(bx(a),60,bx(b),60,INK,2)
s.rect(bx(15),42,bx(35)-bx(15),36,BLUE,'#cfe3ff',2); s.line(bx(26),42,bx(26),78,RED,3)
s.line(bx(5),50,bx(5),70,INK,2); s.line(bx(45),50,bx(45),70,INK,2)
for v,l in [(5,'min 5'),(15,'Q1 15'),(26,'median 26'),(35,'Q3 35'),(45,'max 45')]: s.text(bx(v),30 if l!='Q1 15' else 36,l,11,INK)
reg('us-box-plot','A box-and-whisker plot on a number line from 0 to 50. Minimum 5, first quartile Q1 = 15, median 26, third quartile Q3 = 35, maximum 45. The box spans Q1 to Q3 (the interquartile range, 20).',s)

import random
random.seed(4)
p=Plot(0,10,0,10,xstep=1,ystep=1)
pts=[(x,0.8*x+1+random.uniform(-1.3,1.3)) for x in [0.7,1.5,2.2,3,3.8,4.5,5.3,6,6.8,7.5,8.3,9]]
p.curve(lambda x:0.8*x+1,RED)
for x,y in pts: p.pt(x,y,None,BLUE)
p.tx(2.0,9.0,'line of best fit: y = 0.8x + 1',RED,12,'start')
reg('us-scatter-best-fit','A scatter plot of about twelve points rising from lower left to upper right (a positive correlation), with a straight line of best fit y = 0.8x + 1 passing close to the points.',p)

# ---- geometry
p=Plot(-1,8,-1,6,xstep=1,ystep=1); p.pt(1,1,'A(1, 1)',BLUE,-4,16,'end'); p.pt(7,5,'B(7, 5)',BLUE,0,-8,'end')
p.seg(1,1,7,5,BLUE,2.2); p.seg(1,1,7,1,GREEN,1.6,'5,4'); p.seg(7,1,7,5,GREEN,1.6,'5,4'); p.pt(4,3,'M(4, 3)',RED,8,-8)
p.tx(4,0.5,'6',GREEN); p.tx(7.4,3,'4',GREEN)
reg('us-distance-midpoint','Points A(1, 1) and B(7, 5) joined by a segment. A right triangle with legs 6 and 4 is drawn, so the distance AB = sqrt(6^2 + 4^2) = sqrt(52). The midpoint is M(4, 3).',p)

s=Svg(360,200)
tri=[(30,150),(110,150),(60,80)]
s.text(70,25,'Reflection',12,INK,True); s.text(180,25,'Translation',12,INK,True); s.text(300,25,'Rotation',12,INK,True)
def T(f): return [f(*q) for q in tri]
s.poly([(20,150),(70,150),(40,95)],BLUE,BLUE,1.6,op=0.25); s.line(78,50,78,170,GRAY,1.4,'5,4'); s.poly([(136,150),(86,150),(116,95)],RED,RED,1.6,op=0.25)
s.poly([(140,150),(180,150),(150,105)],BLUE,BLUE,1.6,op=0.25); s.poly([(190,130),(230,130),(200,85)],RED,RED,1.6,op=0.25); s.line(180,148,198,128,GREEN,1.6,arrow=True)
s.poly([(270,160),(310,160),(270,110)],BLUE,BLUE,1.6,op=0.25); s.poly([(270,160),(270,120),(320,160)],RED,RED,1.6,op=0.25); s.dot(270,160,INK,3.5)
s.text(78,185,'over a line',11,GRAY); s.text(190,185,'slide',11,GRAY); s.text(290,185,'turn 90° about a point',11,GRAY)
reg('us-transformations','Three panels. Reflection: a blue triangle and its red mirror image across a dashed vertical line. Translation: a blue triangle slid up and to the right to a red copy of the same size and shape. Rotation: a blue triangle turned 90 degrees about a point to the red copy.',s)

s=Svg(360,220)
s.line(30,70,330,70,INK,2); s.line(30,150,330,150,INK,2); s.line(110,20,230,200,BLUE,2)
for q in [(30,70),(330,70)]: pass
s.text(150,66,'1',12,RED); s.text(172,66,'2',12,GREEN); s.text(130,88,'3',12,GREEN); s.text(160,88,'4',12,RED)
s.text(190,146,'5',12,RED); s.text(215,146,'6',12,GREEN); s.text(175,168,'7',12,GREEN); s.text(208,168,'8',12,RED)
s.text(320,64,'parallel',11,GRAY,'end'); s.text(320,172,'parallel',11,GRAY,'end'); s.text(246,110,'transversal',12,BLUE,'start')
reg('us-parallel-transversal','Two parallel horizontal lines cut by a slanted transversal, forming eight angles numbered 1 to 8. Angles in the same position at each intersection are corresponding angles and are equal; alternate interior angles are equal; same-side interior angles add to 180 degrees.',s)

s=Svg(360,220)
A,B,C=(60,180),(260,180),(150,50)
s.poly([A,B,C],INK,'#e8f0ff',2); s.line(260,180,330,180,INK,2)
s.text(48,196,'A',13,BLUE); s.text(260,198,'B',13,BLUE); s.text(150,42,'C',13,BLUE)
s.text(100,172,'50°',12,RED); s.text(236,172,'60°',12,GREEN); s.text(150,82,'70°',12,PURPLE)
s.arc(260,180,34,0,120,ORANGE,2); s.text(306,150,'120°',12,ORANGE)
reg('us-triangle-angle-sum','Triangle ABC with interior angles 50, 60 and 70 degrees, which add up to 180. Side AB is extended past B; the exterior angle at B is 120 degrees, equal to the sum of the two remote interior angles 50 + 70.',s)
