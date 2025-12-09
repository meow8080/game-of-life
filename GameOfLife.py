## Game of life

import random
import time

DEAD = 0
LIVE = 1

def dead_state(width,height):
    row = [0]*width
    board = [row[:] for _ in range(height)]
    return board

def random_state(width,height):
    state = dead_state(width,height)
    for x in range(0,width):
        for y in range(0,height):
            random_number = random.random()
            if random_number >= 0.85:
                cell_state = 1
            else:
                cell_state = 0
            state[y][x] = cell_state
    return state

def state_width(state):
    return len(state)

def state_height(state):
    return len(state[0])

def render(state):
    display_as  = {
        LIVE : u"\u2588",
        DEAD : " "
    }
    lines = []
    for y in range(0, state_height(state)):
        line = ''
        for x in range(0, state_width(state)):
            line += display_as[state[x][y]] * 2
        lines.append(line)
    print ("\n".join(lines))


def count_live_ngbr(board, y, x):
    max_y = state_height(board)
    max_x = state_width(board)
    live_nbr = 0
    for nbr_y in range(y-1,y+2):
        if(nbr_y < 0 or nbr_y >= max_y):
            continue
        for nbr_x in range(x-1,x+2):
            if(nbr_x < 0 or nbr_x >= max_x):
                continue
            if(nbr_y == y and nbr_x == x):
                continue
            if(board[nbr_x][nbr_y] == 1):
                live_nbr += 1

    return live_nbr


def next_board_state(input_board):
    next_state = dead_state(state_width(input_board),state_height(input_board))
    for y in range(state_height(input_board)):
        for x in range(state_width(input_board)):
            live_nbrs = count_live_ngbr(input_board, y, x)
            current_state = input_board[x][y]
            if current_state == 1:
                if live_nbrs < 2 or live_nbrs >3:   #underpopulation or overpopulation
                    next_state[y][x] = 0
                else:
                    next_state[y][x] = 1
            else:
                if live_nbrs == 3:   ## reproduction
                    next_state[y][x] = 1
                else:
                    next_state[y][x] = 0
    return next_state


def load_board_state(filepath):
    with open(filepath, 'r') as f:
        lines = [l.rstrip() for l in f.readlines()]
    
    height = len(lines)
    width = len(lines[0])
    board = dead_state(width,height)

    for y, line in enumerate(lines):
        for x,char in enumerate(line):
            board[x][y] = int(char)
    return board


def run_forever(initial_state):
    current_state = initial_state
    while True:
        render(current_state)
        next_state = next_board_state(current_state)
        current_state = next_state
        time.sleep(0.5)

if __name__ == "__main__":
    init_state = random_state(100, 500)
    # init_state = load_board_state('./toad.txt')
    run_forever(init_state)
