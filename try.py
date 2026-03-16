from SA import SA
from GD import GD
from SA_GD import SA_GD
from math import cos,sin,pi
def f(pos):
    x,y=pos
    return 20 +x**2+y**2-10*(cos(2*pi*x)+cos(2*pi*y))
def g(pos):
    # a realy complex one
    x,y=pos
    return sin(2*pi*x)*cos(2*pi*y)+x**2+y**2
def dg(pos):
    x,y=pos
    dx=2*x+2*pi*cos(2*pi*x)*cos(2*pi*y)
    dy=2*y-2*pi*sin(2*pi*x)*sin(2*pi*y)
    return [dx,dy]
if __name__=="__main__":
    best=SA(g,initial_pos=[5,5],tem0=100,loss_tem=0.9995,search_num=100,limit=1e-3)
    print("best pos:",best)
    print("best value:",g(best))
    GD_best=GD(g,dg,initial_pos=[5,5],initial_step=1,loss_step=0.9995,limit=1e-6)
    print("GD best pos:",GD_best)
    print("GD best value:",g(GD_best))
    SA_GD_best=SA_GD(g,dg,initial_pos=[5,5],tem0=100,loss_tem=0.9995,initial_step=1,loss_step=0.9995,limit_tem=1e-3,limit_step=1e-6)
    print("SA_GD best pos:",SA_GD_best)
    print("SA_GD best value:",g(SA_GD_best))