from heapq import *

H=0

p=[
1,0,8,11,6,0,
0,2,H,H,13,0,
15,0,0,3,4,0,

7,0,9,12,0,0,
0,0,H,H,14,0,
0,0,0,10,5,0,
]

e=[
1,2,3,4,5,6,
7,8,H,H,0,0,
0,0,0,0,0,0,

9,10,11,12,13,14,
15,0,H,H,0,0,
0,0,0,0,0,0,
]

def jjs(ast,dxx):
    mapp={dxx:None}
    move=[dxx]
    p=[0]*36
    for dex in move:
        for j in (1,-1,6,-6,18,-18):
            dif=dex+j
            if (not -1<dif<36) or (abs(j)!=18 and dex//18!=dif//18) or (abs(j)==1 and dex//6!=dif//6) or ast[dif] or dif in mapp:continue
            mapp[dif]=dex
            move+=[dif]
            p[dif]=1
    drs=[]
    for i in [i for i in range(36) if p[i] and i not in (8,9,26,27)]:#홀
        load=[]
        while mapp[i]!=None:
            load+=[[i,mapp[i]]]
            i=mapp[i]
        bw=0
        rou=[]
        for fr,ba in load:
            if rou and rou[-1]==fr:
                if bw==fr-ba:rou[-1]=ba
                else: rou+=[ba]
            else: rou=[fr,ba]
            bw=fr-ba
        drs.append([rou[0],rou[::-1]])
    return drs

def main(st,end):
    mapp={st:0}
    load=[(0,0,st)]
    while load:
        h,g,ast=heappop(load)
        g+=1
        move=[ast.index(i) for i in range(1,16)]
        for dex in move:
            if dex<18 and ast[dex+18]!=0:continue #1층인데 2층에 팩 있으면 컨티뉴
            for dif,sw in jjs(ast,dex):
                if dif>=18 and (ast[dif-18]==0 or dif-18==dex):continue #2층인데 아래 팩이 없거나 자신이면 컨티뉴
                asd=list(ast)
                asd[dex],asd[dif]=asd[dif],asd[dex]
                asd=tuple(asd)
                if asd not in mapp:
                    mapp[asd]=ast,sw
                    h=0
                    for i in range(1,16):
                        f,e=asd.index(i),end.index(i)
                        if f!=e:h+=3.5
                        if f>=18 and asd[f-18]!=end[f-18]:h+=2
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
