from heapq import *

p=[
    0,1,7,7,4,0,0,
    5,5,6,6,2,3,0
]
e=[
    0,7,7,0,3,0,0,
    6,6,5,5,1,2,4
]

def main(st,end):
    mapp={st:0}
    load=[(0,0,st)]
    move=range(14)
    while load:
        h,g,ast=heappop(load)
        g+=1
        for dex in move:
            p=ast[dex]
            if not p or dex!=ast.index(p):continue
            p2=2 if p>4 else 1
            if dex>=7 and (dex==end.index(p) or any(ast[dex-7:dex-7+p2])):continue
            asf=list(ast)
            asf[dex:dex+p2]=[0]*p2
            for dif in move:
                if dif==dex or dif%7+p2>7 or any(asf[dif:dif+p2]):continue
                if dif<7:
                    if 0 in asf[dif+7:dif+7+p2]:continue
                    if p2==2 and (asf[dif+7]>4)!=(asf[dif+8]>4):continue
                asd=asf[:]
                asd[dif:dif+p2]=[p]*p2
                asd=tuple(asd)
                if asd not in mapp:
                    mapp[asd]=ast,[dex,dif]
                    h=0
                    for i in range(1,8):
                        f,e=asd.index(i),end.index(i)
                        if f!=e:
                            h+=99 if e>=7 else 3
                            if e>=7 and (asd[e] or i>4 and asd[e+1]):h+=33
                            if f>=7 and asd[f-7]:h+=10
                    if asd==end:
                        print(len(mapp))
                        load=[]
                        while mapp[asd]:
                            asd,sw=mapp[asd]
                            load.append(sw)
                        return load[::-1]
                    heappush(load,(g+h,g,asd))

m=main(tuple(p),tuple(e))
print(len(m))
print(m)
