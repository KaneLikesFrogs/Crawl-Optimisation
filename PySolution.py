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