from collections import deque


def assign_good_and_evil(graph):
    """
    Determines if it is possible to label each node in the graph as
    'good' or 'evil' such that every edge connects a 'good' node to
    an 'evil' node (i.e., the graph is bipartite).

    Uses BFS to attempt a 2-coloring of the graph. If the graph is
    bipartite, returns a dictionary mapping each node to 'good' or 'evil'.
    If not possible, returns None.

    This works because the problem is equivalent to graph bipartiteness:
    can we split nodes into two groups so every edge crosses between them?
    """
    labels = {}  # Maps node -> 'good' or 'evil'

    # We must check every node in case the graph is disconnected
    for start_node in graph.nodes:
        if start_node in labels:
            continue  # Already labeled in a previous BFS traversal

        # BFS from this unvisited node
        queue = deque([start_node])
        labels[start_node] = 'good'  # Assign starting label arbitrarily

        while queue:
            node = queue.popleft()
            current_label = labels[node]
            # The neighbor gets the opposite label
            neighbor_label = 'evil' if current_label == 'good' else 'good'

            for neighbor in graph.neighbors(node):
                if neighbor not in labels:
                    # Unvisited: assign the opposite label and enqueue
                    labels[neighbor] = neighbor_label
                    queue.append(neighbor)
                elif labels[neighbor] != neighbor_label:
                    # Already labeled but with the wrong label — not bipartite
                    return None

    return labels


# ── Example / manual test ───────────────────────────────────────────────────
if __name__ == '__main__':
    import dsc40graph  # pip install dsc40graph

    # Example from the homework (bipartite — should return a valid labeling)
    g1 = dsc40graph.UndirectedGraph()
    g1.add_edge('Michigan', 'OSU')
    g1.add_edge('USC', 'OSU')
    g1.add_edge('USC', 'UCB')
    g1.add_node('UCSD')

    result = assign_good_and_evil(g1)
    print("Bipartite graph result:", result)

    # Verify every edge connects a 'good' node to an 'evil' node
    if result:
        for u, v in g1.edges:
            assert result[u] != result[v], f"Same label on edge ({u}, {v})!"
        print("All edges correctly span good/evil — labeling is valid.")

    # Non-bipartite example: adding Michigan-USC creates an odd cycle
    g1.add_edge('Michigan', 'USC')
    result2 = assign_good_and_evil(g1)
    print("Non-bipartite graph result:", result2)   # Should be None
