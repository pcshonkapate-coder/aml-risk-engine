import networkx as nx
import pandas as pd
import numpy as np

def get_network_graph(customer_ids):
    G = nx.Graph()
    ids = list(customer_ids)
    # Simulate connections between 20% of high-risk users
    for i in range(len(ids)):
        G.add_node(ids[i])
        if i > 0 and i % 3 == 0:
            G.add_edge(ids[i], ids[i-1])
    return G