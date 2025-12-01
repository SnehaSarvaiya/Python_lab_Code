from collections import defaultdict

class GraphColoringCSP:
    def __init__(self, graph, colors):
        """
        graph: dict -> adjacency list {node: [neighbors]}
        colors: list -> available colors
        """
        self.graph = graph
        self.colors = colors
        self.assignment = {}  # node -> assigned color
        self.conflicts = defaultdict(set)  # track conflicts for intelligent backtracking
        self.steps = 0

    def is_consistent(self, node, color):
        """Check if assigning color to node violates constraints"""
        for neighbor in self.graph[node]:
            if self.assignment.get(neighbor) == color:
                return False
        return True

    def select_unassigned_node(self):
        """Select the next unassigned node (simple heuristic)"""
        for node in self.graph:
            if node not in self.assignment:
                return node
        return None

    def backjump(self, node):
        """
        Intelligent backtracking:
        Jump back to the most recent conflicting variable
        """
        if not self.conflicts[node]:
            return None
        return max(self.conflicts[node], key=lambda x: list(self.assignment.keys()).index(x))

    def backtrack(self):
        """Main CSP backtracking search with intelligent backtracking"""
        self.steps += 1
        if len(self.assignment) == len(self.graph):
            return True

        node = self.select_unassigned_node()

        for color in self.colors:
            if self.is_consistent(node, color):
                self.assignment[node] = color
                result = self.backtrack()
                if result:
                    return True
                # Backtrack
                del self.assignment[node]
            else:
                # Record conflict for intelligent backtracking
                for neighbor in self.graph[node]:
                    if self.assignment.get(neighbor) == color:
                        self.conflicts[node].add(neighbor)

        # Intelligent backtracking
        back_node = self.backjump(node)
        if back_node:
            assigned_nodes = list(self.assignment.keys())
            conflict_index = assigned_nodes.index(back_node) + 1
            for n in assigned_nodes[conflict_index:]:
                del self.assignment[n]
            return self.backtrack()

        return False

    def solve(self):
        if self.backtrack():
            return self.assignment, self.steps
        else:
            return None, self.steps


if __name__ == "__main__":
    # Take input from user
    print("Graph Coloring Problem using CSP + Intelligent Backtracking")

    # Number of nodes
    n = int(input("Enter number of nodes: "))

    graph = {}
    for i in range(n):
        node = input(f"Enter node name {i+1}: ")
        neighbors = input(f"Enter neighbors of {node} (space separated): ").split()
        graph[node] = neighbors

    # Colors
    colors = input("Enter available colors (space separated): ").split()

    # Solve
    solver = GraphColoringCSP(graph, colors)
    solution, steps = solver.solve()

    print("\n--- Result ---")
    if solution:
        print("Solution found:")
        for node, color in solution.items():
            print(f"{node} -> {color}")
    else:
        print("No solution exists.")

    print("Steps taken:", steps)
