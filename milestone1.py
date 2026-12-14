import json
import math

def generate_hex_centers(x, y, width, height, a, res):
    x_new=1.5*a
    y_new=math.sqrt(3)*a
    col=0
    while True:
        cx=x+0.5*a+col*x_new
        if cx-a>=x+width:
            break
        if col%2==1:
            row=-1
        else:
            row=0
        while True:
            cy=y+(y_new/2)+row*y_new
            if col%2==1:
                cy+=y_new/2
            if cy-(y_new/2)>=y+height:
                break
            if cy+(y_new/2)>y:
                res.append([round(cx,6), round(cy,6)])
            row+=1
        col+=1
    return res

with open("input/Milestone1_input.json") as f:
    data=json.load(f)

output=[]
for die in data:
    carea=die["care_areas"]
    a=die["side"]
    res=[]
    for rect in carea:
        generate_hex_centers(rect[0],rect[1],rect[2],rect[3],a,res)
    output.append(res)
with open("output/milestone1_output.json","w") as f:
    json.dump(output,f)
print(5/2)