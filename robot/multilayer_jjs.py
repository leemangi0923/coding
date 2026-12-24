from heapq import *


p=[
    # 1층
    1,2,3,4,5,
    0,0,0,0,0,
    0,0,0,0,0,
    # 2층
    6,7,8,9,10,
    0,0,0,0,0,
    0,0,0,0,0,
]

e=[
    0,0,0,0,0,
    0,0,0,0,0,
    6,7,8,9,10,

    0,0,0,0,0,
    0,0,0,0,0,
    5,4,3,2,1,
]


def jjs(ast,dxx,cols=5,layers=2,holes=()):
    """맨 위층이 비어 있는 열을 따라 [도착 인덱스, 경로]를 만든다."""
    size=len(ast)//layers
    top=size*(layers-1)
    dexx=dxx%size
    if not ast[dxx] or (dxx<top and ast[dxx+size]):return []

    mapp={dexx:None}
    move=[dexx]
    slots={dexx:dxx}
    for dex in move:
        for j in (1,-1,cols,-cols):
            dif=dex+j
            if not 0<=dif<size or dif in mapp:continue
            if j in (1,-1) and cols>1 and dex//cols!=dif//cols:continue
            if ast[dif+top]:continue
            mapp[dif]=dex
            move.append(dif)

            # 아래부터 쌓여 있으므로 첫 빈 층에 놓을 수 있다.
            slot=dif
            while ast[slot]:
                slot+=size
            slots[dif]=slot

    drs=[]
    for i in move[1:]:
        if i in holes:continue
        load=[i]
        while mapp[load[-1]] is not None:
            load.append(mapp[load[-1]])
        load.reverse()

        # 평면에서 직선을 압축한 다음 층이 포함된 인덱스로 변환한다.
        sw=[dxx]
        for fr,dx,ba in zip(load,load[1:],load[2:]):
            if dx-fr!=ba-dx:
                sw.append(slots[dx])
        dif=slots[i]
        sw.append(dif)
        drs.append([dif,sw])
    return drs


def main(st,end,cols=5,layers=2,holes=()):
    st,end=tuple(st),tuple(end)
    holes=frozenset(holes)
    if cols<1 or layers<2 or not st or len(st)!=len(end) or len(st)%(cols*layers):
        raise ValueError("같은 크기의 직사각형을 두 층 이상 입력해야 합니다.")
    size=len(st)//layers
    if any(not 0<=i<size for i in holes):
        raise ValueError("홀에는 평면 인덱스를 사용해야 합니다.")
    packs=tuple(sorted(p for p in st if p))
    if any(p<1 for p in packs) or len(set(packs))!=len(packs) or packs!=tuple(sorted(p for p in end if p)):
        raise ValueError("시작과 목표에 같은 양의 팩 번호를 하나씩 입력해야 합니다.")
    for board in (st,end):
        if any(board[i] and i%size in holes for i in range(len(board))):
            raise ValueError("홀에는 팩을 놓을 수 없습니다.")
        if any(board[i] and not board[i-size] for i in range(size,len(board))):
            raise ValueError("윗층 팩 바로 아래에 받침이 있어야 합니다.")
    if st==end:return []

    targets=[end.index(p) for p in packs]
    mapp={st:0}
    load=[(0,0,st)]
    while load:
        h,g,ast=heappop(load)
        g+=1
        move=[ast.index(p) for p in packs]
        for dex in move:
            for dif,sw in jjs(ast,dex,cols,layers,holes):
                asd=list(ast)
                asd[dex],asd[dif]=asd[dif],asd[dex]
                asd=tuple(asd)
                if asd in mapp:continue
                mapp[asd]=ast,sw
                if asd==end:
                    print(len(mapp))
                    route=[]
                    while mapp[asd]:
                        asd,sw=mapp[asd]
                        route.append(sw)
                    return route[::-1]

                # 기본코드의 배열 거리로 탐색 순서를 정한다.
                h=0
                for p,e in zip(packs,targets):
                    f=asd.index(p)
                    h+=abs(f//cols-e//cols)+abs(f%cols-e%cols)
                heappush(load,(g+h,g,asd))
    return None


if __name__=="__main__":
    m=main(p,e)
    if m is None:
        print("이동 경로 없음")
    else:
        print(len(m))
        print(m)
