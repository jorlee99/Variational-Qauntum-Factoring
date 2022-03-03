import numpy as np
from sympy import Symbol
import sympy as sp


def setup_binaries(m):
    m_bin = bin(m)[2:][::-1]
    n_m = len(m_bin)
    # assume symetrical, include conditions for non symetrical
    n_p = n_q = int(np.ceil(n_m/2))
    n_z = n_p + n_q -1
    m_dict = {}
    p_dict = {}
    q_dict = {}
    z_dict = {}
    
    for i, val in enumerate(m_bin):
        m_dict[i] = int(val)
    
    for i in range(n_p):
        p_dict[i] = 'p_' + str(i)
        
    for i in range(n_q):
        q_dict[i] = 'q_' + str(i)

    for i in range(n_z):
        for j in range (i+1):
            if i != j:
                if (j != 0 and i < n_m):
                    z_dict[(j,i)] = 'z_'+str(j) + '_'+ str(i)
                else:
                    pass
            else:
                pass
    p_dict[0] = p_dict[n_p-1] = 1
    q_dict[0] = q_dict[n_q-1] = 1

    return n_p, n_q, n_m, n_z, m_dict, p_dict, q_dict, z_dict


def create_clauses(m_dict, p_dict, q_dict, z_dict):
    clause_equations = []
    n_z = len(m_dict) + int(np.ceil(len(m_dict)/2)) - 1


print(setup_binaries(127))



















