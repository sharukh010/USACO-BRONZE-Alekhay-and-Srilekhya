"""
sample input: 
3
4 10 1
8 13 3
2 6 2
"""
def is_sufficient(num_buckets: int)-> bool: 
    start = min(s) # simulation start time 
    end = max(t) # simulation end time 
    for time in range(start,end+1):
        # is any cow starting milking process  
        if time in s: 
            index = s.index(time) # cow number 
            buckets = b[index]
            num_buckets -= buckets
            if num_buckets < 0:
                # if num_buckets become negative i can say not sufficient 
                return False
        # is any cow ending its milking process 
        if time in t: 
            index = t.index(time)
            buckets = b[index]
            # adding back the free buckets 
            num_buckets += buckets 
    return True 
         
input_file = "Lecture-14/blist.in"
output_file = "Lecture-14/blist.out"

n = None # number of cows 
s = [] # start time of every cow 
t = [] # end time of every cow 
b = [] # buckets count for every cow 


with open(input_file,"r") as file: 
    contents = file.readlines()
    n = int(contents[0]) # reading number of cows 
    for i in range(n): 
        si,ti,bi = map(int,contents[i+1].split())
        s.append(si)
        t.append(ti)
        b.append(bi)

min_buckets = 1 
while True: 
    if is_sufficient(min_buckets): 
        break 
    else: 
        min_buckets += 1 

with open(output_file,"w") as file: 
    print(min_buckets,file=file)