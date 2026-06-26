def minTrips(weight):
    weight.sort()

    i = 0
    j = len(weight) - 1
    trips = 0

    while i <= j:
        if weight[i] + weight[j] <= 3:
            i += 1
        j -= 1
        trips += 1
    return trips


n = int(input())
weight = [float(input()) for _ in range(n)]
print(minTrips(weight))