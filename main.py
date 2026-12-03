from node import Node
from graph import Graph

london = Node("London")
leeds = Node("Leeds")
york = Node("York")

graph = Graph()
graph.add_edge(london, leeds, 195)
graph.add_edge(leeds, york, 25)

graph.dijkstra(london)

print(graph.route(york))
print(york.distance)