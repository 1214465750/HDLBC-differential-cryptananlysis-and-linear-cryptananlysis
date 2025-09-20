import numpy as np
from pysat.solvers import Cadical103
from pysat.formula import IDPool, CNF
from time import time
from sat_基本操作 import *
from 基本操作杂 import *




def player(player):
    nplayer = [None for i in range(64)]
    for i in range(64):
        x = i // 32
        y = (i % 32) // 8
        z = i % 8
        index=57 - 8 * z + 2 * y - x
        nplayer[index] = player[i]
    return nplayer




def hdlbc(rd):
    M = Cadical103()
    vp = IDPool()
    list_state=[]
    state=[vp.id() for i in range(64)]
    list_state.append(state.copy())
    for i in range(rd):
        for i in range(16):
            eq(M, [state[i], state[i + 32], ])
            eq(M, [state[i+16], state[i + 48],])
        state=player(state)
        list_state.append(state.copy())
    for i in range(16):
        eq(M, [state[i], state[i + 32], ])
        eq(M, [state[i+16], state[i + 48],])
    M.add_clause(state)
    # eqc(M,state[0],0)
    sat=M.solve()
    print(sat)
    res=M.get_model()
    for j in range(rd+1):
        for i in range(64):
            a=get_value(res,list_state[j][i])
            print(a,end='')
        print()
    return None

if __name__ == '__main__':
    rd=10
    hdlbc(rd)