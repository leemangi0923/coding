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
            # 첫 칸에서 마지막 칸까지의 거리. 한 칸짜리는 0, 눕힌 팩은 1
            p2=1 if p>4 else 0
            # 아래층 팩은 목표에 있거나, 첫 칸·마지막 칸 바로 위가 차 있으면 건너뜀
            if dex>=7 and (dex==end.index(p) or ast[dex-7] or ast[dex-7+p2]):continue
            asf=list(ast)
            # p2가 0이면 같은 칸, 1이면 오른쪽 칸까지 비움
            asf[dex]=asf[dex+p2]=0
            for dif in move:
                # 마지막 칸의 열 번호가 7 이상이면 층 경계를 넘음
                if dif==dex or dif%7+p2>=7:continue
                # 도착지의 첫 칸과 마지막 칸이 비어 있어야 함
                if asf[dif] or asf[dif+p2]:continue
                if dif<7:
                    # a는 첫 칸 바로 아래, b는 마지막 칸 바로 아래
                    a,b=asf[dif+7],asf[dif+7+p2]
                    if not a or not b:continue
                    if p2 and (a>4)!=(b>4):continue  # 눕힌 팩은 양쪽 받침 높이가 같아야 함
                asd=asf[:]
                # p2가 1이면 오른쪽 칸에도 같은 팩 번호를 넣음
                asd[dif]=asd[dif+p2]=p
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
