# Solution

After re-reading the problem a few times I realised that it was UP TO 8 that could be visited, this means at any point the search can stop. With this in mind I first thought that I would make sure that the tastiness/distance always improved before adding a stop (and then ending if no improvements were found)

~~~Python

# list of dict items describing each spot
tacoSpots = [
    {"spot" : 1,
     "coords": [2,8],
     "tastiness": 7},
    {"spot" : 2,
     "coords": [15,3],
     "tastiness": 7},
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

# starting state
state = {"coords":[0,0],
         "tastiness": 0,
         "distance": 0,
         "ratio" : 0,
         "hunger" : 8
        } 
endStates = []

for firstSpot in range(0,len(tacoSpots)):
    visited = [0,firstSpot + 1]
    spot = tacoSpots[firstSpot]
    xdist = spot["coords"][0] - state["coords"][0]
    ydist = spot["coords"][1] - state["coords"][1]
    distance = pow(pow(xdist,2) + pow(ydist,2),0.5)
    ratio = spot["tastiness"]/distance
    highest = 0
    newState = dict(state)
    newState["coords"] = spot["coords"]
    newState["distance"] = distance
    newState["tastiness"] = spot["tastiness"]
    newState["ratio"] = ratio
    newState["hunger"] = 7
    currentRatio = ratio
    while newState["hunger"] > 0:
        for spot in tacoSpots:
            if spot["spot"] in visited:
                continue
            xdist = spot["coords"][0] - newState["coords"][0]
            ydist = spot["coords"][1] - newState["coords"][1]
            distance = pow(pow(xdist,2) + pow(ydist,2),0.5)
            ratio = spot["tastiness"]/distance
            if ratio > highest:
                highest = ratio
                bestSpot = spot
                bestSpot["distance"] = distance
                bestSpot["ratio"] = ratio
        if bestSpot["spot"] in visited:
            newState["hunger"] -= 1
            continue
        newRatio = (bestSpot["tastiness"]+newState["tastiness"])/(bestSpot["distance"] + newState["distance"])
        visited.append(bestSpot["spot"])
        newState["coords"] = bestSpot["coords"]
        newState["ratio"] = newRatio
        newState["distance"] += bestSpot["distance"]
        newState["tastiness"] += bestSpot["tastiness"]
        newState["hunger"] -= 1
    
    print(newState,visited)

~~~

This is a little messy but returned a list based on routes what'd happen if you went to each spot first. The best route found from this approach is `{'coords': [15, 3], 'tastiness': 49, 'distance': 17.13722436914974, 'ratio': 2.8592728288140585, 'hunger': 0} [0, 7, 5, 6, 2]`. However I realised this algorithim only provides part of the picture. What if going to 1 spot lowered the ratio but the next step raised it again? 

So I took a step back and reframed what I was doing a bit. The options available for each and every single route are 10! (3,628,800). But with the caveat of only visiting up to 8 it is lowered. After creating some functions to determine the permutations available I found that there is instead 2,606,500 different routes for these parameters.

~~~Python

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
    permsOut = set()
    for x in perms:
        for y in range(floor,length):
            permsOut.add(tuple(x[:y]))
    return(sorted(list(permsOut)))

items = [1,2,3,4,5,6,7,8,9,10]
print(len(get_all_permutations(items,8)))

~~~

From here I was able to easily build up some information for each spot and from there determine the best ratio for a each route:

~~~Python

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

~~~

This returns  `{'route': [7, 5, 6, 2, 10, 4], 'tastiness': 97, 'distance': 33.51165531060739, 'ratio': 2.8945153290979557}`. This is a couple of extra stops compared to what my previous algorithim found for a whole extra 0.04 tastiness/distance but did it far more inefficiently. My first try took just 0.0008seconds to run whereas the correct answer instead took 30 seconds to complete and is a brute force approach.

Looking closer at my first attempt the *full* output is 

~~~Python

{'coords': [1, 12], 'tastiness': 19, 'distance': 12.36931687685298, 'ratio': 1.5360589585634423, 'hunger': 0} [0, 1, 8]
{'coords': [14, 1], 'tastiness': 32, 'distance': 17.533126518278145, 'ratio': 1.8251165852616333, 'hunger': 0} [0, 2, 6]
{'coords': [15, 3], 'tastiness': 52, 'distance': 20.286751249339588, 'ratio': 2.563249253706544, 'hunger': 0} [0, 3, 5, 6, 2]
{'coords': [14, 13], 'tastiness': 48, 'distance': 31.32455532033676, 'ratio': 1.5323441788441634, 'hunger': 0} [0, 4, 10]
{'coords': [15, 3], 'tastiness': 44, 'distance': 16.578685525167117, 'ratio': 2.654010170661975, 'hunger': 0} [0, 5, 6, 2]
{'coords': [15, 3], 'tastiness': 32, 'distance': 16.27173682511799, 'ratio': 1.9666001450197348, 'hunger': 0} [0, 6, 2]
{'coords': [15, 3], 'tastiness': 49, 'distance': 17.13722436914974, 'ratio': 2.8592728288140585, 'hunger': 0} [0, 7, 5, 6, 2]
{'coords': [15, 3], 'tastiness': 71, 'distance': 32.43830603451055, 'ratio': 2.188770274393007, 'hunger': 0} [0, 8, 1, 3, 5, 6, 2]
{'coords': [2, 8], 'tastiness': 10, 'distance': 8.94427190999916, 'ratio': 1.118033988749895, 'hunger': 0} [0, 9, 1]
{'coords': [20, 15], 'tastiness': 48, 'distance': 25.42952849487956, 'ratio': 1.8875694061596615, 'hunger': 0} [0, 10, 4]

~~~

Can see that not only has the program has recognised a link between 7,5,6 and 2 it has also recognised the link between 10 and 4 (the "missing" part of the route)

To make my solution more efficient I instead revisited my first attempt. Looking at the above output can see filter the output down to elements that do not contain 7,5,6 or 2 as these have already been "used"

~~~Python
# BEST SO FAR : {'coords': [15, 3], 'tastiness': 49, 'distance': 17.13722436914974, 'ratio': 2.8592728288140585, 'hunger': 0} [0, 7, 5, 6, 2]

{'coords': [1, 12], 'tastiness': 19, 'distance': 12.36931687685298, 'ratio': 1.5360589585634423, 'hunger': 0} [0, 1, 8]
{'coords': [14, 13], 'tastiness': 48, 'distance': 31.32455532033676, 'ratio': 1.5323441788441634, 'hunger': 0} [0, 4, 10]
{'coords': [2, 8], 'tastiness': 10, 'distance': 8.94427190999916, 'ratio': 1.118033988749895, 'hunger': 0} [0, 9, 1]
{'coords': [20, 15], 'tastiness': 48, 'distance': 25.42952849487956, 'ratio': 1.8875694061596615, 'hunger': 0} [0, 10, 4]

~~~

Can see that the next highest ratio is indeed 10 and 4. So really all that is missing from my first attempt was the stitching together the next best non-overlapping routes

This led me to the code below. This returns the correct answer and does so far more quickly. Its still a *little* brute forcey but does so in a far more "informed" manner resulting in a far quicker solution 

~~~Python

import time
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

def route_info(spots,route : list) -> dict:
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

def get_routes(tacoSpots):
    routes = []
    # iterate to find best route from starting at each first spot first
    for spot in range(1,len(tacoSpots)+1):
        hunger = 7
        route = [spot]
        routeInfo = route_info(tacoSpots,route)
        ratio = routeInfo["ratio"]    
        while hunger > 0:
            for nextSpot in range(1,len(tacoSpots)):
                if nextSpot in routeInfo["route"]:
                    continue
                tryRoute = list(route)
                tryRoute.append(nextSpot)
                tryRoute =  route_info(tacoSpots,tryRoute)
                if tryRoute["ratio"] >= ratio:
                    ratio = tryRoute["ratio"]
                    bestSpot = nextSpot
            if bestSpot in routeInfo["route"]:
                hunger -= 1
                continue
            route.append(bestSpot)
            routeInfo = route_info(tacoSpots,route)
            hunger -= 1
        routes.append(routeInfo)
    routes = (sorted(routes,key = lambda d:d["ratio"],reverse=True))
    bestRoute = routes[0] 
    spotsRemaining = []
    for x in tacoSpots:
        if x in bestRoute["route"]:
            continue
        spotsRemaining.append(tacoSpots[x])        
    return(routes)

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

tacoSpots = setup_spots(tacoSpots)
routes = get_routes(tacoSpots)

bestRoute = routes[0]
bestRatio = bestRoute["ratio"]
while True:
    otherRoutes = []
    for x in routes:
        try:
            for spot in x["route"]:
                if spot in bestRoute["route"]:
                    raise
        except:
            continue
        otherRoutes.append(x)
    if otherRoutes == [] or len(bestRoute["route"]) == 8:
        break
    for x in otherRoutes:
        tryRoute = bestRoute["route"] + x["route"]
        tryRoute = tryRoute[:8]
        tryOut = route_info(tacoSpots,tryRoute)
        if tryOut["ratio"] > bestRatio:
            bestRatio = tryOut["ratio"]
            bestRoute = tryOut
print(bestRoute)
print(f"found in {time.time()-start}s")

~~~

The above code was able to be optimised by some of the functions I used for my brute force method (as I tried to make that more efficient to pick up slack)

The result of the code is as follows: 

~~~

{'route': [7, 5, 6, 2, 10, 4], 'tastiness': 97, 'distance': 33.51165531060739, 'ratio': 2.8945153290979557}
found in 0.0005476474761962891s

~~~

