input_file = "Lecture-15/traffic.in"
output_file = "Lecture-15/traffic.out"
# sl - segment low limit 
# sh - segement high limit 
def add(il,ih,sl,sh): 
    return il+sl,ih+sh

def sub(il,ih,sl,sh): 
       #   worst case    best case 
    return max(0,il-sh),max(0,ih-sl)

def inRange(x,l,h): 
    if x>= l and x <= h: 
        return True 
    return False 

def intersection(il,ih,sl,sh):
    low_l = None  # intersection low 
    high_l = None # intersection high 
    # conditons to find lower limit 
    if inRange(il,sl,sh):
        low_l = il 
    elif inRange(sl,il,ih): 
        low_l = sl 
    # conditions to find higher limit 
    if inRange(ih,sl,sh): 
        high_l = ih
    elif inRange(sh,il,ih): 
        high_l = sh 
    return low_l,high_l 

def travel(il,ih,n,backward=False): 
    if backward == False: 
        # forward pass 
        for d in range(1,n+1):
            st = s[d-1] # segment type 
            match st: 
                case "on": 
                    il,ih = add(il,ih,l[d-1],h[d-1])
                case "off": 
                    il,ih = sub(il,ih,l[d-1],h[d-1])
                case "none": 
                    il,ih = intersection(il,ih,l[d-1],h[d-1])
        return il,ih # traffic rate after N
    else: 
        # backward pass  
        for d in range(n,0,-1): 
            st = s[d-1]
            match st: 
                case "on": 
                    il,ih = sub(il,ih,l[d-1],h[d-1])
                case "off": 
                    il,ih = add(il,ih,l[d-1],h[d-1])
                case "none": 
                    il,ih = intersection(il,ih,l[d-1],h[d-1])
        return il,ih # traffic rate before 1 mile 

il = -1001 # initial low limit 
ih = 1001 # initial high limit 
s = [] # segement type 
l = [] # lower limits 
h = [] # higher limits 
n = None 

with open(input_file,"r") as file: 
    contents = file.readlines()
    n = int(contents[0]) # number of segments 
    for i in range(n): 
        si,li,hi = contents[i+1].split()
        li,hi = int(li),int(hi)
        s.append(si)
        l.append(li)
        h.append(hi)
# el -> end low 
# eh -> end high 
el,eh = travel(il,ih,n)
# bl -> begining low 
# bh -> beginging high 
bl,bh = travel(el,eh,n,True)

with open(output_file,"w") as file: 
    print(f"{bl} {bh}",file=file)
    print(f"{el} {eh}",file=file)