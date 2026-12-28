from time import process_time
from State import State
import heapq

goalTest = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]

class Solver:

    def __init__(self, initialState):
        self.initialState = initialState
        self.explored = set()
        self.depth = 0
        self.expandedNodes = 0

    def solve(self):
        before = process_time()
        frontier = [self.initialState]
        self.initialState.getFManhattan()
        self.explored.add(self.initialState.id)
        while frontier:

            state = heapq.heappop(frontier)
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
                    neighbor.getFManhattan()
                    heapq.heappush(frontier, neighbor)
        self.runningTime = process_time() - before
        return False