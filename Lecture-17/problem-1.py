input_file = "Lecture-17/blocks.in"
output_file = "Lecture-17/blocks.out"

def get_char_count(w1,w2): 
    count = {}
    unique_characters = set(w1+w2)
    for char in unique_characters: 
        count[char] = w1.count(char)
        # getting max character count
        count[char] = max(count[char],w2.count(char))
    return count 

def get_overall_char_count(block_char_count): 
    count = {}
    for block in block_char_counts: 
        for char in block: 
            count[char] = count.get(char,0) + block[char]
    return count 
n = None # number of blocks 
front = [] # words on front side 
back = [] # words on back side 


with open(input_file,"r") as file: 
    contents = file.readlines()
    n = int(contents[0])
    for i in range(n): 
        f,b = contents[i+1].split()
        front.append(f)
        back.append(b)

block_char_counts = []
for i in range(n): 
    char_count = get_char_count(front[i],back[i])
    # adding single block character count 
    block_char_counts.append(char_count.copy())

overall_char_count = get_overall_char_count(block_char_counts)

with open(output_file,"w") as file: 
    for char in "abcdefghijklmnopqrstuvwxyz": 
        print(overall_char_count.get(char,0),file=file)