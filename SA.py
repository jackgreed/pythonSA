#lib for SA
from math import exp
from random import random
def do_I_acc(p:float)->bool:
    return random() < p
def should_I_acc(now:float,new:float,tem:float)->bool:
    if(new<now):
        return True
    else:
        chance=exp((now-new)/tem)
        return do_I_acc(chance)
def random_search(current_pos:list,tem:float,search_num:int)->list:
    from math import sin,cos,pi
    search_angles=[2*pi/search_num*i for i in range(search_num)]
    result=[]
    for angle in search_angles:
        angle_x=tem*cos(angle)*random()
        angle_y=tem*sin(angle)*random()
        temp=[current_pos[0]+angle_x,current_pos[1]+angle_y]
        result.append(temp)
    return result
def SA(f,initial_pos:list,tem0:float,loss_tem:float,search_num:int,limit=1e-3)->list:
    tem=tem0
    current_pos=initial_pos
    while(tem>limit):
        # 从当前位置搜索新点
        candidates = random_search(current_pos,tem,search_num)
        # 根据接受准则过滤候选点
        all_test_point = [point for point in candidates if should_I_acc(f(current_pos),f(point),tem)]
        # 如果没有点被接受，保留当前位置
        if(len(all_test_point)==0):
            all_test_point.append(current_pos)
        # 更新当前最优位置
        current_pos = min(all_test_point,key=lambda x:f(x))
        tem*=loss_tem
    return current_pos