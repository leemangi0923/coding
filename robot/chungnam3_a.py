from heapq import *
import time

X=99

pa=[
1,0,X,2,1,
2,0,3,0,3,
X,0,X,0,X,
4,0,0,0,4,
1,2,X,4,3
]

ea=[1,2,4,3]
A=[[0,1,5],[4,3,9],[20,15,21],[24,23,19]]
A1=A[ea.index(1)]
A2=A[ea.index(2)]
A3=A[ea.index(3)]
A4=A[ea.index(4)]

def jjs(ast,dxx):
    mapp={dxx:None}
    move=[dxx]
    p=[0]*25
    for dex in move:
        for j in (1,-1,5,-5):
            dif=dex+j
            if (not -1<dif<25) or (abs(j)==1 and dex//5!=dif//5) or ast[dif] or dif in mapp:continue
            if dif in (2,10,12,14,22):continue
            mapp[dif]=dex
            move+=[dif]
            p[dif]=1
    drs=[]
    for i in [i for i in range(25) if p[i]]:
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
        move=[i for i in range(25) if ast[i] not in (0,99)]
        for dex in move:
            for dif,sw in jjs(ast,dex):
                asd=list(ast)
                asd[dex],asd[dif]=asd[dif],asd[dex]
                asd=tuple(asd)
                if asd not in mapp:
                    mapp[asd]=ast,sw
                    h=0
                    for i in range(25):
                        if asd[i] in (0,99):continue
                        if asd[i]==1 and i not in A1:h+=2
                        elif asd[i]==2 and i not in A2:h+=2
                        elif asd[i]==3 and i not in A3:h+=2
                        elif asd[i]==4 and i not in A4:h+=2
                        if i in (6,8,16,18):h+=1
                    for e,(e1,e2,e3) in zip(end,A):
                        if asd[e1]!=e and asd[e2]==e and asd[e3]==e:h+=2
                    if h==0:
                        print(len(mapp))
                        load=[]
                        while mapp[asd]:
                            asd,sw=mapp[asd]
                            load.append(sw)
                        return load[::-1]
                    heappush(load,(g+h,g,asd))

m=main(tuple(pa),tuple(ea))
print(len(m))
print(m)
