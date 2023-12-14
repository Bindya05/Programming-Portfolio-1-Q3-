import sys
import os
import time
import argparse
import random
from progress import Progress


def load_graph(args):
    """Load graph from text file

    Parameters:
    args -- arguments named tuple

    Returns:
    A dict mapling a URL (str) to a list of target URLs (str).
    """
    # This creates an empty dictionary that the URLs will be loaded into
    graph = {}
    # Iterate through the file line by line
    for line in args.datafile:
        # And split each line into two URLs
        node, target = line.split()
        # Goes through each line of the file and checks if it already exists in the file
        if node not in graph:
            # If not in the file it adds it as a key and a first value
            graph[node] = [target]
        else:
            # If it does exist it adds the target ass a value to the existing node with the first URL
            graph[node].extend([target])
    # We return the graph to the user
    return graph


def print_stats(graph):
    """Print number of nodes and edges in the given graph"""
    # Counts the number of nodes in the graph by getting the length of the graph
    count_nodes = len(graph)
    # Counts the edges by checking all the values liked to a key
    count_edges = sum(len(URLs) for URLs in graph.values())
    # Divides it by two to remove duplicates
    count_edges = count_edges // 2
    # Prints these counts to the user
    print(f"Number of nodes in the graph: {count_nodes}")
    print(f"Number of edges in the graph: {count_edges}")


def stochastic_page_rank(graph, args):
    """Stochastic PageRank estimation

    Parameters:
    graph -- a graph object as returned by load_graph()
    args -- arguments named tuple

    Returns:
    A dict that assigns each page its hit frequency

    This function estimates the Page Rank by counting how frequently
    a random walk that starts on a random node will after n_steps end
    on each node of the given graph.
    """
    # Creates an empty dictionary for all the nodes in the graph
    hit_count = {node: 0 for node in graph}
    # This picks a random node to start on from the graph
    current_node = random.choice(list(graph.keys()))
    # Adds one to the hit_count of the random node selected
    hit_count[current_node] += 1
    # will cycle through the nodes using the steps passed through by the arguments
    for i in range(args.steps):
        # Checks if the node selected has any edges
        if not graph[current_node]:
            # If not it picks a new random node
            current_node = random.choice(list(graph.keys()))
        else:
            # if it does, it picks an random eadge of that node
            current_node = random.choice(graph[current_node])
        # Then adds one to the hit count
        hit_count[current_node] += 1
    # will return the graph of hits after the loop is done
    return hit_count


def distribution_page_rank(graph, args):
    """Probabilistic PageRank estimation

    Parameters:
    graph -- a graph object as returned by load_graph()
    args -- arguments named tuple

    Returns:
    A dict that assigns each page its probability to be reached

    This function estimates the Page Rank by iteratively calculating
    the probability that a random walker is currently on any node.
    """
    # This creates the graph with the probability as a value and the URL as the key
    node_probability = {node: 1 / len(graph) for node in graph}
    # will cycle through the nodes using the steps passed through by the arguments
    for i in range(args.steps):
        # Creates another graph for the probability
        probibility = {node: 0 for node in graph}
        # Loops through each node in the graphs
        for node in graph:
            # gets the probability of  that node
            p = node_probability[node] / len(graph[node])
            for value in graph[node]:
                probibility[value] += p
        # Adds the probability of that node to the node probability graph then move on to the next node
        node_probability = probibility
    # Return the graph with all node probabilities back to user
    return node_probability


# All the arguments that can be passed into the system and there descriptions
parser = argparse.ArgumentParser(description="Estimates page ranks from link information")
parser.add_argument('datafile', nargs='?', type=argparse.FileType('r'), default=sys.stdin,
                    help="Textfile of links among web pages as URL tuples")
parser.add_argument('-m', '--method', choices=('stochastic', 'distribution'), default='stochastic',
                    help="selected page rank algorithm")
parser.add_argument('-r', '--repeats', type=int, default=1_000_000, help="number of repetitions")
parser.add_argument('-s', '--steps', type=int, default=100, help="number of steps a walker takes")
parser.add_argument('-n', '--number', type=int, default=20, help="number of results shown")

if __name__ == '__main__':
    # Allows for arguments to pass into the functions
    args = parser.parse_args()
    # Picks which page rank to use based on arguments passed
    algorithm = distribution_page_rank if args.method == 'distribution' else stochastic_page_rank
    # Creates the graph using the load_graph function
    graph = load_graph(args)
    # Prints the number of nodes and edges using print_stats function
    print_stats(graph)

    start = time.time()
    ranking = algorithm(graph, args)
    stop = time.time()
    time = stop - start

    top = sorted(ranking.items(), key=lambda item: item[1], reverse=True)
    sys.stderr.write(f"Top {args.number} pages:\n")
    print('\n'.join(f'{100 * v:.2f}\t{k}' for k, v in top[:args.number]))
    sys.stderr.write(f"Calculation took {time:.2f} seconds.\n")
