input_file = "Lecture-13/shuffle.in"
output_file = "Lecture-13/shuffle.out"

n = None # number of cows 
shuffle_sequence = None 
final_sequence = None # after 3 shuffles 

with open(input_file,"r") as file: 
    content = file.readlines()
    n = int(content[0])
    shuffle_sequence = list(map(int,content[1].split()))
    final_sequence = list(map(int,content[2].split()))

prev_sequence = final_sequence.copy()
current_sequence = final_sequence.copy()

undo_shuffle_sequence = [0 for i in range(n)]

# finding undo shuffle sequence
# Time complexity: O(N) 
for i in range(n): 
    undo_shuffle_sequence[shuffle_sequence[i]-1] = i +1 

# pefroming shuffles 
# time complexity: O(3N)
for shuffle in range(3):
    for index in range(n):
        # reversing shuffling  
        current_sequence[undo_shuffle_sequence[index]-1] = prev_sequence[index]

    prev_sequence = current_sequence.copy()

with open(output_file,"w") as file: 
    print(*current_sequence,sep="\n",file=file)