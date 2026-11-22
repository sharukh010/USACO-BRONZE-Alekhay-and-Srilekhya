input_file = "Lecture-14/speeding.in"
output_file = "Lecture-14/speeding.out"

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
print(actual_distance,actual_speed_limit)
print(covered_distance,covered_speed_limit)