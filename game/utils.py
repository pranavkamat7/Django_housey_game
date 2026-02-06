import random

COLUMN_RANGES = [
    range(1,11),range(11,21),range(21,31),range(31,41),range(41,51),
    range(51,61),range(61,71),range(71,81),range(81,91)
]

def generate_ticket():
    ticket = [[None]*9 for _ in range(3)]
    column_counts = [0]*9
    
    #step 1 : choose 15 positions (5 per row0)
    positions = []
    for row in range(3):
        cols= random.sample(range(9),5)
        for col in cols:
            positions.append((row,col))
            column_counts[col] +=1
            
    # max 2 per column
    for col in range(9):
        if column_counts[col] >2:
            return generate_ticket()
        
    #next step : fill numbers 
    for col in range(9):
        rows = [r for r in range(3) if (r,col) in positions]
        nums = random.sample(COLUMN_RANGES[col], len(rows))
        nums.sort()
        for r,n in zip(rows, nums):
            ticket[r][col] = n
    return ticket

