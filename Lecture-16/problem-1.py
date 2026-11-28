input_file = "Lecture-16/speeding.in"
output_file = "Lecture-16/speeding.out"

def fill_data(seg_s,seg_e,seg_sl,d,sl,n):
  previous_start = 0 
  for i in range(n): 
    seg_s.append(previous_start)
    seg_e.append(previous_start+d[i])
    seg_sl.append(sl[i])
    previous_start = previous_start + d[i]

def get_speed_limit(current_distance,actual=True):
    if actual == True: 
        for i in range(len(aseg_s)): 
            if current_distance > aseg_s[i] and current_distance <= aseg_e[i]: 
                return aseg_sl[i] 
    else: 
        for i in range(len(cseg_s)): 
                if current_distance > cseg_s[i] and current_distance <= cseg_e[i]: 
                    return cseg_sl[i] 
  
  
n = None 
m = None 
actual_distance = []
actual_speed_limit = []
covered_distance = [] 
covered_speed_limit = [] 

with open(input_file,"r") as file:
  contents = file.readlines()
  n,m = map(int,contents[0].split())
  current_line = 1 
  # loop to take actual speed limit and acutal distance 
  for i in range(n): 
    distance,speed_limit = map(int,contents[current_line].split())
    actual_distance.append(distance)
    actual_speed_limit.append(speed_limit)
    current_line += 1 # moving to next line 

  # loop to take coverd speed limit and covered distance 
  for i in range(m): 
    distance,speed_limit = map(int,contents[current_line].split())
    covered_distance.append(distance)
    covered_speed_limit.append(speed_limit)
    current_line += 1 

aseg_s = [] # actual segment starting point 
aseg_e = [] # actual segment end point 
aseg_sl = [] # actual speed limit 
cseg_s = [] # covered segment starting point  
cseg_e = [] # covered segment ending point 
cseg_sl = [] # covered limit 

# getting ranges of actual segements
fill_data(aseg_s,aseg_e,aseg_sl,actual_distance,actual_speed_limit,n)
# getting ranges of covered segments 
fill_data(cseg_s,cseg_e,cseg_sl,covered_distance,covered_speed_limit,m)

speeding_tickets = 0 
max_speed_exceeded = 0 
for distance in range(1,101): 
    sl = get_speed_limit(distance)
    cs = get_speed_limit(distance,False) # covered speed limit 
    exceeded = cs - sl 
    if exceeded > max_speed_exceeded: 
        max_speed_exceeded = exceeded
        speeding_tickets += 1 

with open(output_file,"w") as file: 
    print(speeding_tickets,file=file)