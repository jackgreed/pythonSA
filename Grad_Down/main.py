from math import cos,sin,pi,exp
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
if __name__=="__main__":
    current_pos=[5,5]
    step=0.01
    loss_step=0.999
    all_test_point=[current_pos]
    while(step>1e-6):
        grad=df(current_pos)
        new_pos=move(current_pos,grad,step)
        if(f(new_pos)<f(current_pos)):
            current_pos=new_pos
            all_test_point.append(current_pos)
        step*=loss_step
    print("best pos:",current_pos)
    print("best value:",f(current_pos))