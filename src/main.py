from DFS import DFS
from BFS import BFS
from Solver import Solver
from State import State
from AstarEuclidean import Euclidean
import numpy as np

def change_representation(path):
    path_1d = [list(map(str,element)) for element in path]
    final_path = '\n'.join(['-'.join(row) for row in path_1d])
    return final_path

def check_length(state):
    if len(state) != 17:
        return False
    else:
        return True

# Get initial state from the user


def get_initial_state():
    initial_state = input("Enter 9 digits from 0 to 8 separated by , : ")
    return initial_state

# get the algorithm from the user to solve the problem


def get_algorithm():
    print("0 : A* manhattan" + "\n" + "1 : A* euclidean" + "\n" + "2 : BFS" + "\n" + "3 : DFS")
    algorithm = input("Choose which algorithm to use:")
    return algorithm

# calling algorithms depending on user choice


def choose_algorithm(algorithm, inital_state):
    initial = State(inital_state, '', None)
    if algorithm == '0':
        solution_info(Solver(initial))
    elif algorithm == '1':
        solution_info(Euclidean(initial))
    elif algorithm == '2':
        solution_info(BFS(initial))
    elif algorithm == '3':
        solution_info(DFS(initial))

# printing the goal information: running time, depth,...etc


def solution_info(solver):
    solver = solver
    solver.solve()
    solution_path = solver.finalState.getPath()
    no_of_steps = len(solution_path) - 1

    for current_step in range(1,len(solution_path)):

        print('Step number ' + str(current_step) + ' ' + '\n' + change_representation(solution_path[current_step].board))
        print('move: ' + solution_path[current_step].direction)

    print('Number of steps: ' + str(no_of_steps))
    print('Cost of the path: ' + str(no_of_steps))
    print('Number of expanded nodes: ' + str(solver.expandedNodes))
    print('Depth: ' + str(solver.depth))
    print('Running Time: ' + str(solver.runningTime))


# preprocessing initial state:  converting initial state (string type) to 2D list


def string_to_2dlist(initial):
    initial = initial.split(',')
    initial = [int(letter) for letter in initial]
    initial = np.reshape(initial, (3, 3))
    initial = initial.tolist()
    return initial


# program start point
initial_state = get_initial_state()

while not check_length(initial_state):
    print("WRONG!!! try again")
    initial_state = get_initial_state()

algorithm = get_algorithm()
initial_state = string_to_2dlist(initial_state)
choose_algorithm(algorithm, initial_state)