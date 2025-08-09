#  File: Spiral.py
#  Student Name: Nihaarika Vegesana
#  Student UT EID: nv7342

import sys


# Input: in_data - handle to the input file
# Output: integer size of the spiral, odd integer between 1 and 100
def get_dimension(in_data):
    dimension = in_data.readline()
    try:
        if (int(dimension) <= 99 and int(dimension) >= 1):
            return int(dimension)
        else:
            return -1
    except ValueError:
        return -1
# Input: n - size of spiral
# Output: returns a 2-D list representing a spiral

def create_spiral(n):
    spiral = [[0 for x in range(n)] for y in range(n)]
    s=n//2
    spiral [s][s] = 1
    num=2
    for r in range(1,s+1):
        spiral [s-r+1][s+r] = num
        num += 1
        for c in range(1,r*2):
            spiral[s+c-r+1][s+r] = num
            num+=1
        for c in range(1,r*2+1):
            spiral[s+r][s-c+r] = num
            num+=1
        for c in range(0,r*2):
            spiral[s-c+r-1][s-r] = num
            num+=1
        for c in range(1,r*2+1):
            spiral[s-r][s+c-r] = num
            num+=1
    return spiral


# Input: in_data - handle to input file
#        spiral - the number spiral
# Output: calls method for each integer in file
def print_adjacent_sums(in_data, spiral):
    data = in_data.readlines()
    for i in data:
        print(sum_adjacent_numbers(spiral, i))



# Input: spiral - the number spiral
#        n - the number to find the adjacent sum for
# Output: integer that is the sum of the
#         numbers adjacent to n in the spiral
#         if n is outside the range return 0
def sum_adjacent_numbers(spiral, n):
    length = len(spiral)
    row,col = 1,1
    try:
        for i in range(length):
            for j in range(len(spiral[i])):
                if spiral[i][j] == int(n):
                    row, col = i, j
    except ValueError:
        return "Invalid data"
    sum = 0
    xp = [1,1,0,-1,-1,-1,0,1]
    yp = [0,1,1,1,0,-1,-1,-1]
    for x,y in zip(xp,yp):
        try:
            if(row+y != -1 and col+x != -1):
                sum += spiral[row+y][col+x]
        except IndexError:
            pass
    return sum





# Added for debugging only. No changes needed.
# Do not call this method in submitted version of your code.
# Input: spiral - the number spiral
# Output: printed spiral
def print_spiral(spiral):
    for i in range(0, len(spiral)):
        for j in range(0, len(spiral[0])):
            row_format = '{:>4}'
            print(row_format.format(spiral[i][j]), end='')
        print()


''' ##### DRIVER CODE #####
    ##### Remember to change the debug flag before submitting. '''

# set the input source - change to False before submitting
debug = False
if debug:
    in_data = open('spiral.in')
else:
    in_data = sys.stdin

# get the spiral size from the file
size = get_dimension(in_data)

# if valid spiral size
if size != -1:
    
    # create the spiral
    spiral = [[]]
    spiral = create_spiral(size)

    # use following line for debugging only
    # print_spiral(spiral)

    # process and print adjacent sums
    print_adjacent_sums(in_data, spiral)
else:
    print ("Invalid spiral size")

