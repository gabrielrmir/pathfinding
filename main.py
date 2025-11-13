import pygame
import random
import graph
import numpy as np

map_size = (32, 32)
screen_size = (16*32+16, 16*32+16)
node_density = 0.5
scale = 16

def generate_graph():
    mat = np.zeros(map_size).astype(int)
    nodes = {}
    lines = []
    last: None | graph.Node
    last = None
    first = True
    for y in range(map_size[0]):
        last = None
        for x in range(map_size[1]):
            if random.random() <= node_density:
                mat[y,x] = 1
                n = graph.Node((x,y))
                nodes[(x,y)] = n
                if last:
                    lines.append(graph.Line(last, n))
                if first:
                    n.color = 'blue'
                    first = False
                last = n
    if last:
        last.color = 'blue'

    for x in range(map_size[1]):
        last = None
        for y in range(map_size[0]):
            if mat[y,x] == 1:
                n = nodes[(x,y)]
                if last:
                    lines.append(graph.Line(last, n))
                last = n

    return graph.Graph(nodes, lines)

def draw_graph(surface, graph, origin, scale):
    for line in graph.lines:
        pos_start = (origin[0]+line.n1.x*scale, origin[1]+line.n1.y*scale)
        pos_end = (origin[0]+line.n2.x*scale, origin[1]+line.n2.y*scale)
        pygame.draw.line(surface, 'black', pos_start, pos_end)

    for pos in graph.nodes:
        node = graph.nodes[pos]
        center = (origin[0]+pos[0]*scale, origin[1]+pos[1]*scale)
        pygame.draw.circle(surface, node.color, center, 4)

def main():
    pygame.init()
    screen = pygame.display.set_mode(screen_size)
    clock = pygame.time.Clock()
    running = True

    g = generate_graph()
    last_keys = pygame.key.get_pressed()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_r] and last_keys[pygame.K_r] != keys[pygame.K_r]:
            g = generate_graph()
        last_keys = keys

        screen.fill('white')
        draw_graph(screen, g, (16,16), scale)
        pygame.display.flip()

        clock.tick(60)

    pygame.quit()

if __name__ == '__main__':
    main()
