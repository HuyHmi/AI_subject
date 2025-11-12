def readmtk(fname):
    with open(fname, "r") as f:
        sodinh = int(f.readline().strip())
        print(sodinh)
        adj = []
        for i in range(sodinh):
            line = list(map(int, f.readline().strip().split()))
            adj.append(line)
            print(line)
    return sodinh, adj

def readh(filename):
    with open (filename, "r") as f:
        h = list(map(int, f.readline().split()))
        print(h)
    return h
    
def LeoDoi(sodinh, adj, start, stop):
    OPEN=[start]
    CLOSE=[]
    CHA = [-1]*sodinh
    print(CHA)
    while len(OPEN) > 0:
        n = OPEN.pop(0) #lay phan tu đầu danh sách
        print(f"n = {n}")
        CLOSE.append(n)
        print(f"CLOSE = {CLOSE}")
        if n == stop:
            print(f"Tim thay duong di tu {start} den {stop}")
            i = stop
            while i != -1:
                print(i,end="<=")
                i = CHA[i]
            return True
        Tn = []
        for i in range(sodinh):
            if adj[n][i] > 0 and i not in OPEN and i not in CLOSE:
                Tn.append(i)
                CHA[i] = n
        Tn.sort()
        print(f"Tn = {Tn}")
        OPEN = Tn + OPEN
        print(f"OPEN = {OPEN}")
        print(f"CHA = {CHA}")
    print("Khong tim thay")
    
if __name__ == "__main__":
    sodinh, adj = readmtk("mtk.txt")
    h = readh("nc.h")
    LeoDoi(sodinh, adj, 0, 9)