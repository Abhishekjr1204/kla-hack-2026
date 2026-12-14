import json
import math

def hex_overlaps_rect(cx,cy,a,x1,y1,x2,y2):
    r_in=math.sqrt(3)*a/2.0
    px=max(x1,min(cx,x2))
    py=max(y1,min(cy,y2))
    dx=abs(cx-px)
    dy=abs(cy-py)
    if dx*dx+dy*dy<=r_in*r_in+1e-9:
        return True
    if x1<=cx<=x2 and y1<=cy<=y2:
        return True
    for i in range(6):
        ang=math.radians(60*i)
        vx=cx+a*math.cos(ang)
        vy=cy+a*math.sin(ang)
        if x1-1e-9<=vx<=x2+1e-9 and y1-1e-9<=vy<=y2+1e-9:
            return True
    return False

def get_hex_centers_for_rect(x1,y1,x2,y2,origin_x,origin_y,a,offsets,seen_centers,res):
    x_step=1.5*a
    y_step=math.sqrt(3)*a
    half_y=y_step/2.0
    col_start=math.floor((x1-a-origin_x)/x_step)-1
    col_end=math.ceil((x2+a-origin_x)/x_step)+1
    for col in range(col_start,col_end+1):
        cx=origin_x+col*x_step
        y_base=origin_y if col%2==0 else origin_y+half_y
        row_start=math.floor((y1-half_y-y_base)/y_step)-1
        row_end=math.ceil((y2+half_y-y_base)/y_step)+1
        for row in range(row_start,row_end+1):
            cy=y_base+row*y_step
            pt=(round(cx,6),round(cy,6))
            if pt in seen_centers:
                continue
            if hex_overlaps_rect(cx,cy,a,x1,y1,x2,y2):
                seen_centers.add(pt)
                res.append([pt[0],pt[1]])

with open("input/Milestone1_input.json") as f:
    data=json.load(f)

output=[]
cos_sin=[(math.cos(math.radians(60*i)),math.sin(math.radians(60*i))) for i in range(6)]

for die in data:
    carea=die["care_areas"]
    a=die["side"]
    bounds=[(rect[0],rect[1],rect[0]+rect[2],rect[1]+rect[3]) for rect in carea]
    x_min=min(b[0] for b in bounds)
    y_min=min(b[1] for b in bounds)
    offsets=[(a*cs[0],a*cs[1]) for cs in cos_sin]
    seen_centers=set()
    res=[]
    for x1,y1,x2,y2 in bounds:
        get_hex_centers_for_rect(x1,y1,x2,y2,x_min,y_min,a,offsets,seen_centers,res)
    output.append(res)

with open("output/milestone1_output.json","w") as f:
    json.dump(output,f)

print("over")
