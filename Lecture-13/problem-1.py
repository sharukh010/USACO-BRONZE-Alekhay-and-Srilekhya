input_file = "Lecture-13/lostcow.in"
output_file = "Lecture-13/lostcow.out"

x = None 
y = None 

with open(input_file,"r") as file: 
    content = file.readlines()
    x,y = map(int,content[0].split())

direction = 1 
current_location = x 
total_distance = 0 
steps = 1 
while True: 
    destination = x+(direction*steps)
    # distance cliping between 0 to 1000 
    if destination < 0: 
        destination = 0 
    elif destination > 1000: 
        destination = 1000 
    # distance between current location and destination 
    distance = abs(current_location-destination)
    if destination >= y: 
        # how much distance we will cover if destination is after 
        # bessi location 
        distance = abs(current_location-y)
        total_distance += distance 
        break 
    total_distance += distance 
    current_location = destination
    steps *= 2 # doubling the steps for next try 
    direction *= -1 # flipping the direction 

with open(output_file,"w") as file: 
    file.write(str(total_distance))