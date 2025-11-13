class Node():
    def __init__(self, pos):
        self.pos = pos
        self.x = self.pos[0]
        self.y = self.pos[1]
        self.lines = []
        self.color = 'black'

class Line():
    def __init__(self, n1, n2):
        self.n1 = n1
        self.n2 = n2

class Graph():
    def __init__(self, nodes, lines):
        self.nodes = nodes
        self.lines = lines
