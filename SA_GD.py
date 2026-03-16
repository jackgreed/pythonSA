#a lib for SA_GD
def move(pos:list,grad:list,step:float)->list:
    return [pos[i]-step*grad[i] for i in range(len(pos))]
def do_I_acc(p:float)->bool:
    from random import random
    return random() < p
def should_I_acc(now:float,new:float,tem:float)->bool:
    from math import exp
    if(new<now):
        return True
    else:
        chance=exp((now-new)/tem)
        return do_I_acc(chance)
def noise(step:float, tem:float, tem0:float)->list:
    from math import sin,cos,pi
    from random import random
    alpha = tem/tem0
    angle = 2*pi*random()
    radius = step * (0.5 + 5*alpha) * random()
    return [radius*cos(angle), radius*sin(angle)]
def SA_GD(f,df,initial_pos:list,tem0:float,loss_tem:float,initial_step:float,loss_step:float,limit_tem:float=1e-3,limit_step:float=1e-6)->list: 
    tem=tem0
    step=initial_step
    current_pos=initial_pos
    while(tem>limit_tem and step>limit_step):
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
    return current_pos