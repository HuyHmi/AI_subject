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
    
def BranchandBound(sodinh, adj, h, start, stop):
    OPEN = [start]
    fmin = float('inf')
    CLOSE = []
    CHA = [-1]*sodinh
    g = [float('inf')]*sodinh
    f = [float('inf')]*sodinh
    g[start] = 0
    f[start] = h[start]
    print(f"g = {g}")
    flag = False
    print(f"f = {f}")
    while len(OPEN) > 0:
        n = OPEN.pop(0)
        print(f"n = {n}")
        CLOSE.append(n)
        print(f"CLOSE = {CLOSE}")
        if n == stop:
            flag = True
            if f[n] < fmin:
                print(f"Cap nhap fmin = {f[n]}")
                fmin = f[n]
            else: print(f"fmin < f[n]")
        elif f[n] < fmin: #n khong la dinh stop
            print("Tim cac dinh ke")
            Tn = [] #res cac dinh ke
            for i in range(sodinh):
                if adj[n][i] > 0:
                    # 4 TH: i in OPEN, CLOSE ; NOT in ; in OPEN ; in CLOSE
                    if i not in OPEN and i not in CLOSE:
                        print(f"{i} not in OPEN and {i} not in CLOSE")
                        g[i] = g[n] + adj[n][i]
                        f[i] = g[i] + h[i]
                        Tn.append(i)
                        CHA[i] = n
                    elif i in OPEN and i not in CLOSE:
                        print(f"{i} in OPEN and {i} not in CLOSE")
                        gnew = g[n] + adj[n][i]
                        fnew = gnew + h[i]
                        print(f"Fnew = {fnew}")
                        if fnew < f[i]:
                            print(f"fnew < f[i]: {fnew} < {f[i]}")
                            g[i] = gnew
                            f[i] = fnew
                            CHA[i] = n
                    elif i not in OPEN and i in CLOSE:
                        print(f"{i} not in OPEN and {i} in CLOSE")
                        gnew = g[n] + adj[n][i]
                        fnew = gnew + h[i]
                        print(f"Fnew = {fnew}")
                        if fnew < f[i]:
                            print(f"fnew < f[i]: {fnew} < {f[i]}")
                            g[i] = gnew
                            f[i] = fnew
                            Tn.append(i)
                            CHA[i] = n
                    elif i in OPEN and i in CLOSE:
                        print(f"{i} in OPEN and {i} in CLOSE")
                        gnew = g[n] + adj[n][i]
                        fnew = gnew + h[i]
                        print(f"Fnew = {fnew}")
                        if fnew > f[i]:
                            print(f"fnew < f[i]: {fnew} < {f[i]}")
                            g[i] = gnew
                            f[i] = fnew
                            CHA[i] = n          
            #sort Tn
            print(f"g = {g}")
            print(f"f = {f}")
            Tn = sorted(Tn, key = lambda x : f[x])
            print(f"Tn sort = {Tn}")
            #Chen Tn vao OPEN
            OPEN = Tn + OPEN
            print(f"OPEN = {OPEN}")
            print(f"CHA = {CHA}")
        else: print(f"fn > fmin : {f[n]} > {fmin}: xen tia")

        pass
    #OPEN RONG
    if not flag:
        print("Khong tim thay duong di")
    else:
        print("Tìm thấy đường đi!")
        path = []
        i = stop
        while i != -1:
            path.append(i)
            i = CHA[i]
        path.reverse()
        print("Đường đi tối ưu (Branch and Bound):")
        print(" → ".join(map(str, path)))
        print(f"Chi phí fmin = {fmin}")

    
if __name__ == "__main__":
    sodinh, adj = readmtk("NhanhCan/nc.mtk")
    h = readh("NhanhCan/nc.h")
    BranchandBound(sodinh, adj, h, 0, 7)
