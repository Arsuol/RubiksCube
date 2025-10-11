import os
import kociemba
from random import randint as randint

# Sticker colors
C_W = '\033[97m\033[107m'
C_O = '\033[93m\033[103m'
C_G = '\033[32m\033[42m'
C_R = '\033[31m\033[41m'
C_B = '\033[34m\033[44m'
C_Y = '\033[33m\033[43m'
RESET = '\033[0m'

# Cube Structure:
# Store all Edges in a list
# Store solved cube with W/Y/G/B first
# Edge[0]  = 0  = AQ (WB)
# Edge[1]  = 1  = BM (WR)
# Edge[2]  = 2  = CI (WG)
# Edge[3]  = 3  = DE (WO)
# Edge[4]  = 4  = UK (YG)
# Edge[5]  = 5  = VO (YR)
# Edge[6]  = 6  = XS (YB)
# Edge[7]  = 7  = ZG (YO)
# Edge[8]  = 8  = RH (BO)
# Edge[9]  = 9  = LF (GO)
# Edge[10] = 10 = JP (GR)
# Edge[11] = 11 = TN (BR)

solved_edge_list= [
    ['W', 'B'], ['W', 'R'], ['W', 'G'], ['W', 'O'],
    ['Y', 'G'], ['Y', 'R'], ['Y', 'B'], ['Y', 'O'],
    ['B', 'O'], ['G', 'O'], ['G', 'R'], ['B', 'R']
]

# Store all Corners in a list
# Store solved cube with W/Y first and then clockwise order
# Corner[0] = 0 = AER (WOB)
# Corner[1] = 1 = BQN (WBR)
# Corner[2] = 2 = CMJ (WRG)
# Corner[3] = 3 = DIF (WGO)
# Corner[4] = 4 = UGL (YOG)
# Corner[5] = 5 = VKP (YGR)
# Corner[6] = 6 = XOT (YRB)
# Corner[7] = 7 = ZSH (YBO)
solved_corner_list = [
    ['W', 'O', 'B'], ['W', 'B', 'R'], ['W', 'R', 'G'], ['W', 'G', 'O'],
    ['Y', 'O', 'G'], ['Y', 'G', 'R'], ['Y', 'R', 'B'], ['Y', 'B', 'O']
]

# Cube string format:
#              |************|
#              |*U1**U2**U3*|
#              |************|
#              |*U4**U5**U6*|
#              |************|
#              |*U7**U8**U9*|
#              |************|
# |************|************|************|************|
# |*L1**L2**L3*|*F1**F2**F3*|*R1**R2**R3*|*B1**B2**B3*|
# |************|************|************|************|
# |*L4**L5**L6*|*F4**F5**F6*|*R4**R5**R6*|*B4**B5**B6*|
# |************|************|************|************|
# |*L7**L8**L9*|*F7**F8**F9*|*R7**R8**R9*|*B7**B8**B9*|
# |************|************|************|************|
#              |************|
#              |*D1**D2**D3*|
#              |************|
#              |*D4**D5**D6*|
#              |************|
#              |*D7**D8**D9*|
#              |************|
def print_cubestring(cubestring):
    # Print the Up face
    for i in [0,3,6]:
        print('    ', end='')
        for j in range(3):
            print(cubestring[i+j], end='')
        print('')
    print('')
    # Print L F R B faces
    for i in [0, 3, 6]:
        for j in [36, 18, 9, 45]:
            print(cubestring[i+j],   end='')
            print(cubestring[i+j+1], end='')
            print(cubestring[i+j+2], end='')
            print(' ', end='')
        print('')
    print('')
    # Print the Bottom face
    for i in [27, 30, 33]:
        print('    ', end='')
        for j in range(3):
            print(cubestring[i+j], end='')
        print('')

def cubestring_to_color(cubestring):
    cubestring = list(cubestring)
    for i in range(len(cubestring)):
        if(cubestring[i] == 'U'): cubestring[i] = C_W+" "+RESET
        if(cubestring[i] == 'L'): cubestring[i] = C_O+" "+RESET
        if(cubestring[i] == 'F'): cubestring[i] = C_G+" "+RESET
        if(cubestring[i] == 'R'): cubestring[i] = C_R+" "+RESET
        if(cubestring[i] == 'B'): cubestring[i] = C_B+" "+RESET
        if(cubestring[i] == 'D'): cubestring[i] = C_Y+" "+RESET
    return cubestring

def cube_to_cubestring(Cube):
    cubestring = []
    # Up Face
    cubestring.extend([Cube[1][0][0], Cube[0][0][0], Cube[1][1][0]])
    cubestring.extend([Cube[0][3][0], 'W',           Cube[0][1][0]])
    cubestring.extend([Cube[1][2][0], Cube[0][2][0], Cube[1][3][0]])
    # Right Face
    cubestring.extend([Cube[1][2][1], Cube[0][1][1], Cube[1][1][2]])
    cubestring.extend([Cube[0][10][1], 'R',           Cube[0][11][1]])
    cubestring.extend([Cube[1][5][2], Cube[0][5][1], Cube[1][6][1]])
    # Front Face
    cubestring.extend([Cube[1][3][1], Cube[0][2][1], Cube[1][2][2]])
    cubestring.extend([Cube[0][9][0], 'G',           Cube[0][10][0]])
    cubestring.extend([Cube[1][4][2], Cube[0][4][1], Cube[1][5][1]])
    # Down Face
    cubestring.extend([Cube[1][4][0], Cube[0][4][0], Cube[1][5][0]])
    cubestring.extend([Cube[0][7][0], 'Y',           Cube[0][5][0]])
    cubestring.extend([Cube[1][7][0], Cube[0][6][0], Cube[1][6][0]])
    # Left Face
    cubestring.extend([Cube[1][0][1], Cube[0][3][1], Cube[1][3][2]])
    cubestring.extend([Cube[0][8][1], 'O',           Cube[0][9][1]])
    cubestring.extend([Cube[1][7][2], Cube[0][7][1], Cube[1][4][1]])
    # Back Face
    cubestring.extend([Cube[1][1][1], Cube[0][0][1], Cube[1][0][2]])
    cubestring.extend([Cube[0][11][0], 'B',           Cube[0][8][0]])
    cubestring.extend([Cube[1][6][2], Cube[0][6][1], Cube[1][7][1]])
    for i in range(len(cubestring)):
        if(cubestring[i] == 'W'): cubestring[i] = 'U'
        if(cubestring[i] == 'O'): cubestring[i] = 'L'
        if(cubestring[i] == 'G'): cubestring[i] = 'F'
        #if(cubestring[i] == 'R'): cubestring[i] = 'R'
        #if(cubestring[i] == 'B'): cubestring[i] = 'B'
        if(cubestring[i] == 'Y'): cubestring[i] = 'D'
    return ''.join(str(e) for e in cubestring)

def print_cube_to_color(Cube):
    cubestring = cube_to_cubestring(Cube)
    cubestring_color = cubestring_to_color(cubestring)
    print_cubestring(cubestring_color)

def edge_swap(Cube, i, j):
    # i and j: edge ids
    tmp0 = Cube[0][i][0]
    tmp1 = Cube[0][i][1]
    Cube[0][i][0] = Cube[0][j][0]
    Cube[0][i][1] = Cube[0][j][1]
    Cube[0][j][0] = tmp0
    Cube[0][j][1] = tmp1
    return Cube

def edge_flip(Cube, i):
    # i: edge id
    tmp = Cube[0][i][0]
    Cube[0][i][0] = Cube[0][i][1]
    Cube[0][i][1] = tmp
    return Cube

# Edge Shuffle
## Minimum cube change is a 3 cycle.
## ex with M2: setup / M2 / de-setup M2 -> swaps 3 edges
## They all keep their orientation
## Or two of them change orientation
##
## There are edge orientation swap algorithms (ex [MU]3 U [M'U]3 U)
## Doing alg 1 time: 2 missoriented edges
## Doing alg 2 times: either 4 missoriented edges (missorient 2 new edges)
##      or 2 missoriented edges (reorient 1 from above and missorient another)
##      or 0 missoriented edges (reorient the 2 edges from first alg)
## This means I can never have an odd number of missoriented edges.
##
## Thus the edge shuffle algorithm can shuffle all edges keeping orientation
## Then change orientation of random edges, 2 by 2.
##
## We need parity if nb_swaps is an odd number
def edge_shuffle(Cube, nb_swaps, nb_flips):
    for i in range(nb_swaps):
        rand1 = randint(0, 11)
        rand2 = randint(0, 11)
        Cube = edge_swap(Cube, rand1, rand2)
    return Cube

#def edge_shuffle_buffer(Cube, nb_swaps, nb_flips, buffer):
#    rand1 = buffer
#    for i in range(nb_swaps):
#        rand2 = randint(0, 11)
#        Cube = edge_swap(Cube, rand1, rand2)
#    return Cube

def corner_swap(Cube, i, j):
    # i and j: corner ids
    print("corner swap: todo")

def corner_flip(Cube, i, direction):
    # i: corner id
    print("corner flip: todo")

# Corner Shuffle
## As with the Edge Shuffle: the minimum change on the cube is a 3 cycle
## A corner 3 cycle changes orientation of 2 corners.
## And there exists corener twist algorithms:
## One corner twists clockwise, one twists anti-clockwise
##
## Thus the corner shuffle algorithm can shuffle all corners keeping orientation
## Then change orientation of two random corners, 
## One twisting clockwise, the other anti-clockwise.
##
## We need parity if nb_swaps is an odd number
def corner_shuffle(Cube, nb_swaps, nb_flips):
    print("corner shuffle: todo")

def parity(Cube):
    print("parity: todo")





##############################################################################
################################### Tests  ###################################
##############################################################################
### Test print cubestring
#solved_cubestring = 'UUUUUUUUURRRRRRRRRFFFFFFFFFDDDDDDDDDLLLLLLLLLBBBBBBBBB'
#print_cubestring(solved_cubestring)
### Test cubestring color (convert and print)
#solved_cubestring = 'UUUUUUUUURRRRRRRRRFFFFFFFFFDDDDDDDDDLLLLLLLLLBBBBBBBBB'
#solved_cubestring_color = cubestring_to_color(solved_cubestring)
#print_cubestring(solved_cubestring_color)
### Test convert cube to cubestring
#Cube = [solved_edge_list, solved_corner_list]
#cubestring = cube_to_cubestring(Cube)
#print_cubestring(cubestring)
### Test print Cube to color
#Cube = [solved_edge_list, solved_corner_list]
#print_cube_to_color(Cube)
### Test edge swap
#Cube = [solved_edge_list, solved_corner_list]
#Cube = edge_swap(Cube, 0, 1)
#print_cube_to_color(Cube)
### Test edge flip
#Cube = [solved_edge_list, solved_corner_list]
#Cube = edge_flip(Cube, 11)
#print_cube_to_color(Cube)

### Test Edge Shuffle
#Cube = [solved_edge_list, solved_corner_list]
#Cube = edge_shuffle(Cube, 4, 0)
##Cube = edge_shuffle_buffer(Cube, 2, 0, 1)
#print_cube_to_color(Cube)
#print(kociemba.solve(cube_to_cubestring(Cube)))
