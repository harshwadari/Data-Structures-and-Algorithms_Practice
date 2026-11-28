# Matrix / Grid zig zag Traversal 
# TC = O(M*N) and SC = O(N * M)
def zigZag(grid:list[list[int]]):
    result = []
    for i in range(len(grid)):
        if i % 2 == 0:
            for j in range(len(grid[0])):
                result.append(grid[i][j])
        else:
            for j in range(len(grid[0])-1,-1,-1):
                result.append(grid[i][j])
    return result 