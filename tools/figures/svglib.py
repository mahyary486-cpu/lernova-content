import math
INK='#1f2328'; BLUE='#1f6feb'; RED='#d1242f'; GREEN='#1a7f37'; GRAY='#9aa4af'; LIGHT='#e6e9ed'; ORANGE='#d9730d'; PURPLE='#8250df'

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

class Svg:
    def __init__(self,w=360,h=240):
        self.w,self.h=w,h; self.o=[]
    def raw(self,s): self.o.append(s)
    def line(self,x1,y1,x2,y2,c=INK,w=1.6,dash=None,arrow=False):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,c,w,d))
        if arrow:
            a=math.atan2(y2-y1,x2-x1); L=9
            p=[(x2,y2),(x2-L*math.cos(a-0.4),y2-L*math.sin(a-0.4)),(x2-L*math.cos(a+0.4),y2-L*math.sin(a+0.4))]
            self.o.append('<polygon points="%s" fill="%s"/>'%(' '.join('%.1f,%.1f'%q for q in p),c))
    def poly(self,pts,c=INK,fill='none',w=1.6,dash=None,op=1):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.o.append('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s"%s/>'%(' '.join('%.1f,%.1f'%q for q in pts),fill,op,c,w,d))
    def path(self,pts,c=BLUE,w=2.2,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(' '.join('%.1f,%.1f'%q for q in pts),c,w,d))
    def circle(self,x,y,r,c=INK,fill='none',w=1.6,op=1):
        self.o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s"/>'%(x,y,r,fill,op,c,w))
    def dot(self,x,y,c=INK,r=3.5): self.o.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>'%(x,y,r,c))
    def ellipse(self,x,y,rx,ry,c=INK,fill='none',w=1.6,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="%s"%s/>'%(x,y,rx,ry,fill,c,w,d))
    def rect(self,x,y,w,h,c=INK,fill='none',sw=1.6,op=1):
        self.o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s"/>'%(x,y,w,h,fill,op,c,sw))
    def text(self,x,y,s,size=13,c=INK,anchor='middle',bold=False):
        self.o.append('<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,size,c,anchor,' font-weight="bold"' if bold else '',esc(s)))
    def arc(self,cx,cy,r,a0,a1,c=INK,w=1.6,fill='none'):
        # angles in degrees, math orientation (counter-clockwise, y up)
        pts=[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/40)),cy-r*math.sin(math.radians(a0+(a1-a0)*i/40))) for i in range(41)]
        if fill!='none':
            self.poly([(cx,cy)]+pts,c=c,fill=fill,w=w,op=0.25)
        else: self.path(pts,c=c,w=w)
    def done(self):
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
                '<rect width="%d" height="%d" rx="10" fill="#ffffff"/>%s</svg>')%(self.w,self.h,self.w,self.h,self.w,self.h,''.join(self.o))

class Plot(Svg):
    def __init__(self,xmin,xmax,ymin,ymax,w=360,h=260,m=(34,16,28,16),grid=True,xstep=1,ystep=1,xlabel='x',ylabel='y',ticks=True):
        super().__init__(w,h)
        self.xmin,self.xmax,self.ymin,self.ymax=xmin,xmax,ymin,ymax
        self.l,self.t,self.b,self.r=m[0],m[1],m[2],m[3]
        if grid:
            x=math.ceil(xmin/xstep)*xstep
            while x<=xmax+1e-9:
                self.line(self.X(x),self.Y(ymin),self.X(x),self.Y(ymax),LIGHT,1); x+=xstep
            y=math.ceil(ymin/ystep)*ystep
            while y<=ymax+1e-9:
                self.line(self.X(xmin),self.Y(y),self.X(xmax),self.Y(y),LIGHT,1); y+=ystep
        ax=self.Y(0) if ymin<=0<=ymax else self.Y(ymin)
        ay=self.X(0) if xmin<=0<=xmax else self.X(xmin)
        self.line(self.X(xmin),ax,self.X(xmax),ax,INK,1.6,arrow=True)
        self.line(ay,self.Y(ymin),ay,self.Y(ymax),INK,1.6,arrow=True)
        self.text(self.X(xmax)-4,ax+14 if ax<h-30 else ax-6,xlabel,12,INK,'end')
        self.text(ay+8,self.Y(ymax)+10,ylabel,12,INK,'start')
        if ticks:
            x=math.ceil(xmin/xstep)*xstep
            while x<=xmax+1e-9:
                if abs(x)>1e-9 and x<xmax-0.3*xstep: self.text(self.X(x),ax+13,('%g'%x),10,GRAY)
                x+=xstep
            y=math.ceil(ymin/ystep)*ystep
            while y<=ymax+1e-9:
                if abs(y)>1e-9 and y<ymax-0.3*ystep: self.text(ay-4,self.Y(y)+4,('%g'%y),10,GRAY,'end')
                y+=ystep
    def X(self,x): return self.l+(x-self.xmin)/(self.xmax-self.xmin)*(self.w-self.l-self.r)
    def Y(self,y): return self.h-self.b-(y-self.ymin)/(self.ymax-self.ymin)*(self.h-self.t-self.b)
    def curve(self,f,c=BLUE,x0=None,x1=None,n=160,w=2.4,dash=None):
        x0=self.xmin if x0 is None else x0; x1=self.xmax if x1 is None else x1
        segs=[[]]
        for i in range(n+1):
            x=x0+(x1-x0)*i/n
            try: y=f(x)
            except Exception: y=None
            if y is None or y!=y or y<self.ymin-1 or y>self.ymax+1:
                if segs[-1]: segs.append([])
                continue
            segs[-1].append((self.X(x),self.Y(y)))
        for s in segs:
            if len(s)>1: self.path(s,c,w,dash)
    def seg(self,x1,y1,x2,y2,c=BLUE,w=2.4,dash=None,arrow=False): self.line(self.X(x1),self.Y(y1),self.X(x2),self.Y(y2),c,w,dash,arrow)
    def pt(self,x,y,label=None,c=RED,dx=6,dy=-6,anchor='start',size=12):
        self.dot(self.X(x),self.Y(y),c)
        if label: self.text(self.X(x)+dx,self.Y(y)+dy,label,size,c,anchor)
    def tx(self,x,y,s,c=INK,size=12,anchor='middle',bold=False): self.text(self.X(x),self.Y(y),s,size,c,anchor,bold)
