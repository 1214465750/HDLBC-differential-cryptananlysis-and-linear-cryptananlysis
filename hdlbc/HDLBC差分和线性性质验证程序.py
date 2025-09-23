import time
from 基本操作杂 import *
import numpy  as np
'''
我们只对hdlbc-64进行测试
'''

n=10

def player(player):
    nplayer = np.zeros(64, dtype=np.bool_)
    for i in range(64):
        x = i // 32
        y = (i % 32) // 8
        z = i % 8
        index=57 - 8 * z + 2 * y - x
        nplayer[index] = player[i]
    return nplayer

def RA(p1,p2,k):
    np1 = np.roll(p1,-1)
    np2 = np.roll(p2, -8)
    return (~(np1&np2))^k^np2

def keyschedule(mk,rd):
    RK1 = np.zeros((rd,16),dtype=np.bool_)
    RK2 = np.zeros((rd, 16), dtype=np.bool_)
    mmk=mk.copy()
    for i in range(rd):
        consti=np.zeros(32,dtype=np.bool_)
        for j in range(32):
            consti[j]=(i>>j)%2
        mmk=player(mmk)
        lk=mmk[:32]
        lk=np.roll(lk,-16)
        rk=mmk[32:]
        lk=~(rk&lk)
        rk=lk^rk^consti
        RK1[i]=rk[:16]
        RK2[i] = rk[16:]
        mmk[:32]=lk
        mmk[32:]=rk
    return RK1,RK2
def hdlbc_enc(P,mk,rd):
    S = np.zeros(64, dtype=np.bool_)

    RK1,RK2=keyschedule(mk,rd)

    for i in range(rd):
        RA1=RA(P[:16],P[32:48],RK1[i])
        RA2=RA(P[16:32],P[48:],RK2[i])
        S[48:]=RA1^P[16:32]
        S[16:32] = RA1 ^ P[48:]
        S[:16]=RA2^P[32:48]
        S[32:48]=RA2^P[:16]

        P=player(S)


    return P

def linear_test(rd,n):
    s=0
    for i in range(n):
        s+=one_linear_test(rd)
    if s==0:
        return 1
    else:
        return 0

def suiji_linear_test(rd,n):
    s=0
    for i in range(n):
        s+=one_suiji_linear_test()
    if s==0:
        return 1
    else:
        return 0

def suiji_diff_test(rd,n):
    s=0
    for i in range(n):
        s+=one_suiji_diff_test()
    if s==0:
        return 1
    else:
        return 0

def diff_test(rd,n):
    s=0
    for i in range(n):
        s+=one_diff_test(rd)
    if s==0:
        return 1
    else:
        return 0


def one_linear_test(rd):
    P = np.random.randint(0, 2, 64, dtype=np.bool_)
    mk = np.random.randint(0, 2, 64, dtype=np.bool_)

    C=hdlbc_enc(P,mk,rd)
    a=np.logical_xor.reduce(C)^np.logical_xor.reduce(P)
    # print('线性输入输出掩码为全1的时候,全部明密文比特异或的值为',int(a))
    return a
def one_diff_test(rd):
    P1 = np.random.randint(0, 2, 64, dtype=np.bool_)
    P2 = np.random.randint(0, 2, 64, dtype=np.bool_)
    mk = np.random.randint(0, 2, 64, dtype=np.bool_)

    C1 = hdlbc_enc(P1, mk, rd)
    C2 = hdlbc_enc(P2, mk, rd)
    a = np.logical_xor.reduce(C1^C2) ^ np.logical_xor.reduce(P1^P2)
    # print('明文差分和密文差分异或起来的重量的奇偶性为', int(a))
    return a

def one_suiji_linear_test():
    P=np.random.randint(0, 2, 64, dtype=np.bool_)
    C=np.random.randint(0, 2, 64, dtype=np.bool_)
    a=np.logical_xor.reduce(C)^np.logical_xor.reduce(P)
    return a

def one_suiji_diff_test():
    P1=np.random.randint(0, 2, 64, dtype=np.bool_)
    P2 = np.random.randint(0, 2, 64, dtype=np.bool_)
    C1=np.random.randint(0, 2, 64, dtype=np.bool_)
    C2 = np.random.randint(0, 2, 64, dtype=np.bool_)
    a=np.logical_xor.reduce(C1^C2)^np.logical_xor.reduce(P1^P2)
    return a

def linear_distinguish_test(rd):
    num_test=2000
    num_correct=0
    sect_hdlbc=np.random.randint(0,2,num_test,dtype=np.bool_)
    for i in range(num_test):
        is_hdlbc=sect_hdlbc[i]
        if is_hdlbc==1:
            value=linear_test(rd,n)
            if value==1:
                num_correct+=1
        if is_hdlbc==0:
            value=suiji_linear_test(rd,n)
            if value==0:
                num_correct+=1
    print(num_correct)
def diff_distinguish_test(rd):
    num_test=2000
    num_correct=0
    sect_hdlbc=np.random.randint(0,2,num_test,dtype=np.bool_)
    for i in range(num_test):
        is_hdlbc=sect_hdlbc[i]
        if is_hdlbc==1:
            value=diff_test(rd,n)
            if value==1:
                num_correct+=1
        if is_hdlbc==0:
            value=suiji_diff_test(rd,n)
            if value==0:
                num_correct+=1
    print(num_correct)
if __name__ == '__main__':
    rd=25
    t1=time.time()
    linear_distinguish_test(rd)
    t2=time.time()
    get_time(t2-t1)


