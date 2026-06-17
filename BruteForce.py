import time

# function to setup spots so process is not needlessly repeated. Can just total up the distances and tastiness to determine ratio at the end
def setup_spots(spots : list) -> dict:
    # list of dict items describing each spot
    tacoSpots = list(spots)
    nextSpots = dict()
    for x in tacoSpots:
        spot = x["spot"]
        coords = x["coords"]
        item = dict()
        for y in tacoSpots:
            subitem = dict()
            if y["spot"] == spot: # for self is data from start
                xdist = y["coords"][0]
                ydist = y["coords"][1]
                distance = pow(pow(xdist,2) + pow(ydist,2),0.5)
                subitem[f"startTastiness"] = y["tastiness"]
                subitem[f"startDistance"] = distance    
                item[y["spot"]] = subitem
                continue
            xdist = x["coords"][0] - y["coords"][0]
            ydist = x["coords"][1] - y["coords"][1]
            distance = pow(pow(xdist,2) + pow(ydist,2),0.5)
            subitem["distance"] = distance
            subitem["tastiness"] = y["tastiness"]
            item[y["spot"]] = subitem
        nextSpots[spot] = item
    return nextSpots


# recursive function that gets list of permutations
def get_static_permutations(items : list):
    
    if len(items) == 1:
        return [items]
    permsOut = []
    for x in range(len(items)):
        permutations = get_static_permutations(items[:x] + items[x+1:])
        for permutation in permutations:
            permsOut.append([items[x],*permutation])
    return permsOut

# returns all permutations of all lengths inside items
def get_all_permutations(items: list,length = 0,floor = 1) -> list:
    if length == 0 or length>len(items):
        length = len(items) 
    if floor < 1 or floor > length:
        floor = 1
    perms = get_static_permutations(items)
    length += 1
    permsOut = []
    for x in perms:
        for y in range(floor,length):
            permsOut.append(tuple(x[:y]))
    return(sorted(list(set(permsOut))))

def route_info(spots,route : list):
    routeSpots = []
    for x in route:
        routeSpots.append(spots[x])
    tastiness = routeSpots[0][route[0]]['startTastiness']
    distance = routeSpots[0][route[0]]['startDistance']
    for x in range(0,len(route)):
        try:
            distance += routeSpots[x][route[x+1]]['distance']
            tastiness += routeSpots[x][route[x+1]]['tastiness']
        except :
            pass
    routeInfo = {"route" : route,
                 "tastiness" : tastiness,
                 "distance" : distance,
                 "ratio" : tastiness/distance
                }
    return routeInfo

tacoSpots = [
       {"spot" : 1,
       "coords": [2,8],
       "tastiness": 7},
       {"spot" : 2,
       "coords": [15,3],
       "tastiness": 17},
       {"spot" : 3,
       "coords": [6,6],
       "tastiness": 8},
       {"spot" : 4,
       "coords": [20,15],
       "tastiness": 30},
       {"spot" : 5,
       "coords": [11,2],
       "tastiness": 12},
       {"spot" : 6,
       "coords": [14,1],
       "tastiness": 15},
       {"spot" : 7,
       "coords": [7,3],
       "tastiness": 5},
       {"spot" : 8,
       "coords": [1,12],
       "tastiness": 12},
       {"spot" : 9,
       "coords": [3,6],
       "tastiness": 3},
       {"spot" : 10,
       "coords": [14,13],
       "tastiness": 18},
   ]
start = time.time()
spots = setup_spots(tacoSpots)
items = list(num for num in range(1,1+len(spots)))
routes = get_all_permutations(items)
bestRoute  = {"route" : [],
              "tastiness" : 0,
              "distance" : 0,
              "ratio" : 0
            }
for route in routes:
    out = route_info(spots,route)
    if out["ratio"] > bestRoute["ratio"]:
        bestRoute = out
print(bestRoute)
print(f"found in {time.time()-start}s")

