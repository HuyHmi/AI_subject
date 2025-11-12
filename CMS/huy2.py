def readmtk(filename):
    with open(filename) as f:
        sodinh = int(f.readline())
        print("DINH:", sodinh)
        adj = []
        for i in range(sodinh):
            line = list(map(int, f.readline().strip().split()))
            adj.append(line)
            print(line)
    return sodinh, adj


def readh(filename):
    h = []
    with open(filename) as f:
        sodinh = int(f.readline())
        for _ in range(sodinh):
            parts = list(map(int, f.readline().strip().split()))
            h.append(parts)
    return h


def checkin(arr, val):
    return val in arr


def CMS(sodinh, adj, h, start, stop):
    OPEN = [start]
    CLOSE = []
    Tn = []
    CHA = [-1] * sodinh
    g = [float('inf')] * sodinh
    g[start] = h[start][1]

    print(f"CHA = {CHA}")

    while len(OPEN) > 0:
        n = OPEN.pop(0)
        print(f"n = {n}")
        CLOSE.append(n)
        print(f"CLOSE = {CLOSE}")

        if n == stop:
            print(f" {start}  {stop}")
            i = stop
            while i != -1:
                print(i,end="<=")
                i = CHA[i]
            print()
            return True

        Tn = []
        for i in range(sodinh):
            if adj[n][i] != 0 and not checkin(OPEN, i) and not checkin(CLOSE, i):
                Tn.append(i)
                CHA[i] = n
                g[i] = g[n] + h[i][1]
            elif adj[n][i] != 0 and checkin(OPEN, i):
                g_new = g[n] + h[i][1]
                if g_new < g[i]:
                    g[i] = g_new
                    CHA[i] = n

        print(f"Tn = {Tn}")
        OPEN = Tn + OPEN
        OPEN = sorted(OPEN, key=lambda x: g[x])
        print(f"OPEN = {OPEN}")
        print(f"CHA = {CHA}")
        print(f"g = {g}")

    print(f" {start}  {stop}")
    return False


if __name__ == "__main__":
    sodinh, adj = readmtk("CMS\cms.adj")
    h = readh("CMS\cms.h")
    CMS(sodinh, adj, h, 0, 9)