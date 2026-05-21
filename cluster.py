def cluster(graph, weights, level):
    seen = set()
    answer = []

    for node in graph.nodes:
        if node not in seen:
            group = set()
            todo = [node]
            seen.add(node)

            while todo:
                curr = todo.pop()
                group.add(curr)

                for nxt in graph.neighbors(curr):
                    if nxt not in seen and weights(curr, nxt) >= level:
                        seen.add(nxt)
                        todo.append(nxt)

            answer.append(frozenset(group))

    return frozenset(answer)
