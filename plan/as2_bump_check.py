#!/usr/bin/env python3
# AS2 (LEMMA-P-GATE §16): explicit bump-avoidance test for the Theorem M segment, x* = Re q + sqrt3 theta, maps with -sqrt3 theta < Re q <= 0.
# RESULT 2026-12-06: 30 maps; parabola/box test and exact hill test pass in all 30.
import sys; sys.path.insert(0,'/home/dashmir/papers/plan')
import numpy as np
from k3_arc_check import Fam, q_continued
SQ3=np.sqrt(3)
n=ok_par=ok_exact=ok_box=0; fails=[]
for s in [1e-3,1e-2,0.05,0.25,0.5,0.75,1.0]:
    C=np.logspace(-3,6,19); qs=q_continued(s,C)
    for c in C:
        q=qs[float(c)]; th=q.imag; c3=s*c*c/3
        if not (q.real<=0 and q.real+SQ3*th>0): continue
        xs=(q.real+SQ3*th)*(1-1e-9); A=xs-q.real
        t=np.linspace(0,1,20001); w=xs+t*(q-xs); neg=w.real<0
        n+=1
        # explicit: outside {Re < -c2 Im^2}  or  above Y_b
        Yb=2/(3*np.sqrt(3*c3))
        par=np.all((w.real[neg]>=-c*w.imag[neg]**2)|(w.imag[neg]>Yb))
        # exact bump: point is in bump iff below the hill beta_P(y) = (-c2 y^2, y - c3 y^3)
        y=np.linspace(0,1/np.sqrt(c3),200001); bx=-c*y*y; by=y-c3*y**3
        # for each w with Re<0, hill height at abscissa Re w: by at y with -c2 y^2 = Re w  (Re monotone in y)
        yy=np.sqrt(np.clip(-w.real[neg]/c,0,None)); inside_range=yy<1/np.sqrt(c3)
        hill=np.where(inside_range, yy-c3*yy**3, -1)
        exact=np.all(w.imag[neg]>hill)
        ok_par+=par; ok_exact+=exact
        if not par: fails.append((s,c,round(q.real,3),round(th,3)))
print('maps in -sqrt3 theta < Re q <= 0:',n,' explicit parabola/box test passes:',ok_par,' exact hill test passes:',ok_exact)
print('explicit test fails at:',fails)
