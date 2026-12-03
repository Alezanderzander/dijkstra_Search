from edge import Edge
from heapq import heappush, heappop, heapify

class Graph:
    def __init__(self):
        self.open_list = []

    def add_edge(self, node1, node2, weight):
        forward_edge = Edge(node1, node2, weight)
        backwards_edge = Edge(node2, node1, weight)
        node1.add_edge(forward_edge)
        node2.add_edge(backwards_edge)

    def dijkstra(self, origin):

        current = None
        origin.distance = 0
        heappush(self.open_list, origin)
        origin.is_in_open_list = True

        while len(self.open_list) > 0:
            current = heappop(self.open_list)
            current.is_in_open_list = False
            current.removed = True

            for edge in current.edges:
                neighbour = edge.node2
                if neighbour.removed:
                    continue

                new_distance = current.distance + edge.weight
                if new_distance < neighbour.distance:
                    neighbour.distance = new_distance
                    neighbour.parent = current
                    heapify(self.open_list)

                if not neighbour.is_in_open_list:
                    heappush(self.open_list, neighbour)


    def route(self, destination):
        path = []
        node = destination
        while node is not None:
            path.append(node.name)
            node = node.parent
        path.reverse()
        return path