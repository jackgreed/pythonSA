#a lib for GD
def move(pos:list,grad:list,step:float)->list:
    return [pos[i]-step*grad[i] for i in range(len(pos))]
def GD(f,df,initial_pos:list,initial_step:float,loss_step:float,limit:float=1e-6)->list:
    current_pos=initial_pos
    step=initial_step
    while(step>limit):
        grad=df(current_pos)
        new_pos=move(current_pos,grad,step)
        if(f(new_pos)<f(current_pos)):
            current_pos=new_pos
        step*=loss_step
    return current_pos