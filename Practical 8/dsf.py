def dfs(node, visited, adj):
  visited[node] = 1
  result.append(node)
  for n in adj[node]:
    if visited[n] == 0:
      dfs(n,visited,adj)


n = 8
adj = [[], [2,3],[1,3,6], [2], [1,5,7], [4,8], [2], [4,8], [5,7]]
visited =[0]*(n+1)
result = []
dfs(1,visited,adj)
print(result)


