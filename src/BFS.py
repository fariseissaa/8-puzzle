from time import process_time
from collections import deque
from State import State
from Solver import Solver

goalTest = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]


class BFS(Solver):

    def solve(self):

        before = process_time()
        frontier = deque([self.initialState])
        self.explored.add(self.initialState.id)
        while frontier:

            state = frontier.popleft()
            state.getFManhattan()
            if (state.board == goalTest):
                self.finalState = state
                self.runningTime = process_time() - before
                return True
            self.expandedNodes += 1
            if state.depth + 1 > self.depth:
                self.depth = state.depth
            for neighbor in state.neighbors():
                if neighbor.id not in self.explored:
                    self.explored.add(neighbor.id)
                    frontier.append(neighbor)
        self.runningTime = process_time() - before
        return False