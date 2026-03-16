#mix SA with GD
from math import cos,sin,pi,exp
from random import random
def f(pos):
    x,y=pos
    return 20 +x**2+y**2-10*(cos(2*pi*x)+cos(2*pi*y))
def df(pos):
    x,y=pos
    dx=2*x+10*2*pi*sin(2*pi*x)
    dy=2*y+10*2*pi*sin(2*pi*y)
    return [dx,dy]
def move(pos,grad,step):
    return [pos[0]-step*grad[0],pos[1]-step*grad[1]]
def do_I_acc(p:float)->bool:
    return random() < p
def should_I_acc(now:float,new:float,tem:float)->bool:
    if(new<now):
        return True
    else:
        chance=exp((now-new)/tem)
        return do_I_acc(chance)
def noise(step, tem, tem0):
    alpha = tem/tem0
    angle = 2*pi*random()
    radius = step * (0.5 + 5*alpha) * random()
    return [radius*cos(angle), radius*sin(angle)]

if __name__=="__main__":

    tem0 = 50
    tem = tem0
    current_pos=[5,5]

    loss_tem=0.999
    step=0.02
    loss_step=0.9995

    while tem>1e-3 and step>1e-6:

        # 1. GD
        grad=df(current_pos)
        gd_pos=move(current_pos,grad,step)

        # 2. SA扰动
        n = noise(step, tem, tem0)
        noisy_pos=[gd_pos[0]+n[0], gd_pos[1]+n[1]]

        # 3. 判定
        if should_I_acc(f(gd_pos), f(noisy_pos), tem):
            current_pos=noisy_pos
        else:
            current_pos=gd_pos

        tem*=loss_tem
        step*=loss_step
    print("best pos:",current_pos)
    print("best value:",f(current_pos))
