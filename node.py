import sys
class Node:
    def __init__(self, name):
        self.name = name
        self.distance = sys.maxsize
        self.parent = None
        self.removed = False
        self.is_in_open_list= False
        self.edges = []

    def add_edge(self, edge):
        self.edges.append(edge)

    def __lt__(self, other_node):
        return self.distance < other_node.distance
