"""DART Studio 프로젝트 상단에 두는 사용자 제공 PLC 통신 함수."""


def R(n1, sc, c):
    m=chr(5)+'00RSB06%DW'+str(1000+n1)[1:]+('0'+hex(sc)[2:])[-2:]+chr(4)
    serial_write(ser,m.encode());wait(0.045)
    rx=ser.read(ser.inWaiting()).decode()[10:-1]
    vv=[int(rx[i*4:i*4+4],16) for i in range(len(rx)//4)]
    return vv if c else vv[0]


def W(n1, n2):
    m=chr(5)+'00WSS0106%DW'+str(1000+n1)[1:]+('000'+str(hex(n2)[2:]))[-4:]+chr(4)
    serial_write(ser,m.encode());wait(0.02)
    rx=ser.read(ser.inWaiting()).decode()


def MR(n1):
    m=chr(5)+'00RSS0106%MX'+str(1000+n1)[1:]+chr(4)
    serial_write(ser,m.encode());wait(0.045)
    rx=ser.read(ser.inWaiting()).decode()
    return int(rx[11])
