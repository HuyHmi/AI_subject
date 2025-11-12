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

def tomau(sodinh, adj):
    bac = [0]*sodinh
    for i in range(sodinh):
        for j in range(sodinh):
            if adj[i][j] == 1:
                bac[i] += 1
    print(f"bac do thi: {bac}")
    OPEN = []
    for i in range(sodinh):
        OPEN.append(i)
    print(f"OPEN = {OPEN}")

    #Sap xep tang dan theo bac
    OPEN = sorted(OPEN, key=lambda x: bac[x], reverse = True)
    print(f"OPEN sort = {OPEN}")

    mau = 0
    color = [-1] * sodinh
    while len(OPEN) > 0:
        n = OPEN.pop(0)
        print(f"n = {n}")
        color[n] = mau
        #tim cac dinh khong ke voi n de to mau
        Tn = []
        for i in range(sodinh):
            if adj[n][i] == 0 and color[i] == -1: #chua to mau
                #dua cac dinh tiem nang vao Tn
                Tn.append(i)
                
        print(f"Tn = {Tn}")
        #Chi giu lai cac dinh khong ke nhau trong Tn
        for i in Tn: #0, 1, 2
            for j in Tn:
                if i!=j and adj[i][j]==1:
                    Tn.remove(j)
        print(f"Tn sau khi loai bo cac dinh ke: {Tn}")

        #To mau
        for i in Tn:
            color[i] = mau

            #xoa dinh da to ra khoi OPEN
            OPEN.remove(i)
            print(f"color = {color}")
            print(f"OPEN = {OPEN}")
        mau += 1 #tang mau de to dinh tiep theo
        
    #Het dinh: STOP



if __name__ == "__main__":
    sodinh, adj = readmtk("GREEDY/tomau.mtk")
    tomau(sodinh, adj)
