class Node:
    def __init__(self, number: int):
        self.number = number
        self.connections = set()
        self.coords = None

    def set_coords(self, x:int = 0, y:int = 0):
        self.coords = (x, y)

    def get_connection_count(self):
        return len(self.connections)

    def is_explored(self):
        return self.coords is not None

    def get_explored_connection_count(self, nodes):
        return len(list(filter(lambda n: nodes[n].is_explored(), self.connections)))


def add_connection(node: Node, number: int):
    node.connections.add(number)


def are_ideals_true(coords, ideals):
    for number in ideals.keys():
        if not (coords[number][0] == ideals[number][0] and coords[number][1] == ideals[number][1]):
            return False
    return True


def main(input_lines):
    nodes = {}

    for input_line in input_lines:
        number_str, connections_str = input_line.split("-")
        
        number = int(number_str)

        node = Node(number)

        nodes[number] = node

        for connection_str in connections_str.split(","):
            add_connection(node, int(connection_str))

    for number in list(nodes.keys()):
        for connection in nodes[number].connections:
            if connection not in nodes:
                nodes[connection] = Node(connection)
            add_connection(nodes[connection], number)

    # Grid has been generated at this point. Time to generate coords.

    for number in nodes:
        if nodes[number].get_connection_count() == 2:
            start = number
            break

    x_counter, y_counter = 0, 0

    nodes[start].set_coords(x_counter, y_counter)

    current = start

    while nodes[current].get_connection_count() == 3 or current == start:
        for connection in nodes[current].connections:
            if nodes[connection].get_connection_count() < 4 and not nodes[connection].is_explored():
                current = connection
                x_counter += 1
                nodes[current].set_coords(x_counter, y_counter)
                break

    column_start = start
    
    while True:
        for connection in nodes[column_start].connections:
            if nodes[connection].get_connection_count() < 4 and not nodes[connection].is_explored():
                column_start = connection
                break

        x_counter = 0
        y_counter += 1
        nodes[column_start].set_coords(x_counter, y_counter)
        current = column_start

        while nodes[current].get_connection_count() != nodes[column_start].get_connection_count() or current == column_start:
            for connection in nodes[current].connections:
                # print(nodes[connection].is_explored(), nodes[connection].get_explored_connection_count(nodes))
                if not nodes[connection].is_explored() and nodes[connection].get_explored_connection_count(nodes) == 2:
                    current = connection
                    x_counter += 1
                    nodes[current].set_coords(x_counter, y_counter)
                    break

        if nodes[current].get_connection_count() == 2:
            break

    # every node should have coords
    # important nodes:

    ideals = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
        }

    original_coords = {
        1: nodes[1].coords,
        2: nodes[2].coords,
        3: nodes[3].coords
    }

    for coord_switch in [(0,0), (1, -1)]:
        for mirror in [(1,1), (-1,1), (1,-1), (-1,-1)]:
            coords = original_coords.copy()
            diff = (ideals[1][0] - coords[1][0+coord_switch[0]]*mirror[0], ideals[1][1] - coords[1][1+coord_switch[1]]*mirror[1])
            for number in list(coords.keys()):
                coords[number] = (coords[number][0+coord_switch[0]]*mirror[0]+diff[0], coords[number][1+coord_switch[1]]*mirror[1]+diff[1])

            if are_ideals_true(coords, ideals):
                coords_2026 = nodes[2026].coords
                result = (coords_2026[0+coord_switch[0]]*mirror[0]+diff[0], coords_2026[1+coord_switch[1]]*mirror[1]+diff[1])
                print(f"Success!\n\tResult:\t2026:\t{result}\n\tcoord switch:\t{coord_switch[0]==1}\n\tmirror:\t\t{mirror}\n\ttranslation:\t{diff}")
                print(f"")
                break
        else:
            print(f"Failed!\n\tcoord switch:\t{coord_switch[0]==1}\n\tmirror:\t\t{mirror}\n\ttranslation:\t{diff}")
