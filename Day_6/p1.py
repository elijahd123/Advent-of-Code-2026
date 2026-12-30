class Node:
    def __init__(self, number: int):
        self.number = number
        self.connections = set()


def add_connection(node: Node, number: int):
    node.connections.add(number)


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

    #print(list(map(lambda N: (N.number, N.connections), filter(lambda N: len(N.connections) not in [2,3,4], nodes.values()))))

    while len(nodes) > 1:
        to_remove = []
        for number in list(nodes.keys()):
            if len(nodes[number].connections) < 4:
                to_remove.append((number, (nodes[number].connections)))
                del nodes[number]

        for bad_connection, numbers in to_remove:
             for number in numbers:
                  if number not in nodes:
                      continue
                  nodes[number].connections.remove(bad_connection)

    print(list(nodes.keys())[0])

        