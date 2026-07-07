from heapq import heappush,heappop
goal=(
    (1,2,3),
    (4,5,6),
    (7,8,0)
)

start=(
    (0,1,3),
    (4,2,6),
    (7,5,8)
    )

def misplaced_tiles(state):
    count = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != 0 and state[i][j] != goal[i][j]:
                count += 1
    return count


def manhattan_distance(state):
    goal_positions = {
        value: (row_index, column_index)
        for row_index, row in enumerate(goal)
        for column_index, value in enumerate(row)
    }

    distance = 0
    for row_index in range(3):
        for column_index in range(3):
            value = state[row_index][column_index]
            if value == 0:
                continue
            goal_row, goal_column = goal_positions[value]
            distance += abs(row_index - goal_row) + abs(column_index - goal_column)
    return distance



def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j
            

def get_neighbors(state):
    x,y= find_blank(state)
    moves=[(-1,0),(1,0),(0,-1),(0,1)]
    neighbors=[]

    for dx,dy in moves:
        nx=x+dx
        ny=y+dy
        if 0<=nx<3 and 0<=ny<3:
            board=[list(row) for row in state]
            board[x][y],board[nx][ny]=board[nx][ny],board[x][y]
            neighbors.append(tuple(map(tuple,board)))

    return neighbors

def reconstruct_path(parent,current):
    path=[]
    while current is not None:
        path.append(current)
        current = parent[current]
    return path[::-1]
    

def astar(start,heuristic):
    pq=[]
    heappush(pq,(heuristic(start),0,start))
    parent={start:None}
    g_cost = {start:0}
    expanded = 0

    while pq:
        f,g,current = heappop(pq)
        expanded+=1
        if current == goal:
            return reconstruct_path(parent,current),expanded
        for neighbor in get_neighbors(current):
            new_g= g+1
            if neighbor not in g_cost or new_g<g_cost[neighbor]:
                g_cost[neighbor]=new_g
                f_cost=new_g+heuristic(neighbor)
                heappush(pq,(f_cost,new_g,neighbor))
                parent[neighbor]=current
    return None,expanded