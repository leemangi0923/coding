# DART Studio 기본 로봇 이동 코드

`route`의 각 경로에서 첫 칸은 집는 위치이고 마지막 칸은 놓는 위치다. `map[m1]`의 팩 번호로 좌표 배열과 그리퍼 함수를 고르고, `ikin(...,3)`으로 접근 위치의 관절값을 구한다.

```python
for rou in route:
    m1,m2=rou[0],rou[-1]
    pos,hold=[pos_g,gr] if map[m1] in (1,4) else [pos_a,ar]
    aa,cc=[900,900] if n!=m else [400,400]
    m=n
    t=0
    pp=ikin(trans(pos[m1],[0,0,100,0,0,0,]),3)
    movej(pp,aa,cc)
    movel(trans(pos[m1],[0,0,40,0,0,0,]))
    hold(1)
    W(100+m1,0)
    movel(trans(pos[m1],[0,0,43,0,0,0,]),r=20)
    for j in rou[1:]:
        movel(trans(pos[j],[0,0,43,0,0,0,]),r=20)
    movel(trans(pos[m2],[0,0,40,0,0,0,]))
    hold(0)
    movel(trans(pos[m2],[0,0,100,0,0,0,]),r=20)
```

- `n`은 이번에 쓸 그리퍼다. `aa,cc`를 계산하기 전에 `n=1 if map[m1] in (1,4) else 0`처럼 정한다.
- `m`은 직전에 선택한 그리퍼다. 루프에 들어가기 전에 시작 자세에 맞춰 정한다. `aa,cc`는 `movej()`에 넘기는 관절 속도와 가속도다.
- `W(100+m1,0)`은 PLC에서 출발 칸을 비우는 줄이다. 다음 이동이 갱신된 배치를 읽을 수 있도록 팩을 놓은 뒤 `map`과 도착 칸 표시를 과제에 맞춰 갱신한다.
