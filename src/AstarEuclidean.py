from time import process_time
from State import State
from Solver import Solver
import heapq

goalTest = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]


class Euclidean(Solver):

    def solve(self):
        before = process_time()
        frontier = [self.initialState]
        self.initialState.getFEuclidean()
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
                if not ((neighbor.id in self.explored)):
                    self.explored.add(neighbor.id)
                    neighbor.getFEuclidean()
                    heapq.heappush(frontier, neighbor)
        self.runningTime = process_time() - before
        return False