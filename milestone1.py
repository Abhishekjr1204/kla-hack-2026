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
    x_min=min(rect[0]for rect in carea)
    y_min=min(rect[1]for rect in carea)
    x_max=max(rect[0]+rect[2] for rect in carea)
    y_max=max(rect[1]+rect[3] for rect in carea)
    all_centers=[]
    generate_hex_centers(x_min,y_min,x_max,y_max,a,all_centers)
    for pt in all_centers:
        cx,cy=pt[0],pt[1]
        corners=[[cx+a*math.cos(math.radians(60*i)),cy+a*math.sin(math.radians(60*i))]for i in range(6)]
        found=False
        for rect in carea:
            for c in corners:
                if rect[0]<=c[0]<=rect[0]+rect[2] and rect[1]<=c[1]<=rect[1]+rect[3]:
                    res.append(pt)
                    found=True
                    break
            if found:
                break
    output.append(res)
with open("output/milestone1_output.json","w") as f:
    json.dump(output,f)
