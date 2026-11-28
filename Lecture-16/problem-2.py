input_file = "Lecture-16/cbarn.in"
output_file = "Lecture-16/cbarn.out"

n = None 
capacity = [] 

def get_distances_covered(n,capacity): 
    distances = [] 
    # starting room 
    for room in range(n): 
        # assuming room is the starting room 
        distance = 0 
        curr_room = ( room + 1 ) % n 
        steps = 0 
        while curr_room != room: 
            steps += 1 # increasing step count 
            # calculating collective steps 
            distance += steps * capacity[curr_room]
            curr_room = (curr_room + 1) % n # moving to next room 
        distances.append(distance)
    return distances

with open(input_file,"r") as file: 
    contents = file.readlines()
    n = int(contents[0])
    for i in range(n): 
        capacity.append(int(contents[i+1]))

distances = get_distances_covered(n,capacity)

with open(output_file,"w") as file: 
    print(min(distances),file=file)