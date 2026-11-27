def kruskal(vertx, edge):
  edge.sort(key=lambda x: x[2])
  groups = [{v} for v in vertx]
  mst = []
  cost = 0

  for i, j, weight in edge:
    grp_i = None
    grp_j = None

    for group in groups:
      if i in group:
        grp_i = group
      if j in group:
        grp_j = group

    if grp_i != grp_j:
      mst.append((i, j, weight))
      cost += weight
      grp_i.update(grp_j)
      groups.remove(grp_j)

  return mst, cost

vertices = ['A', 'B', 'C']
edges = [('A', 'B', 5), 
        ('B', 'C', 3), 
         ('A', 'C', 1)]

mst, cost = kruskal(vertices, edges)
print("MST:", mst)
print("Cost:", cost)