import numpy as np
from sympy import Symbol, Sum, sympify


def setup_binaries(m):
    m_bin = bin(m)[2:][::-1]
    n_m = len(m_bin)
    # assume symetrical, include conditions for non symetrical
    n_p = n_q = int(np.ceil(n_m/2))
    n_c = n_p + n_q - 1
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

    for i in range(n_c):
        for j in range (i+1):
            if i != j:
                if (j != 0 and i < n_m):
                    z_dict[(j,i)] = 'z_' + str(j) + '_' + str(i)
                else:
                    pass
            else:
                pass
    p_dict[0] = p_dict[n_p-1] = 1
    q_dict[0] = q_dict[n_q-1] = 1

    return m_dict, p_dict, q_dict, z_dict


def create_clauses(m_dict: dict, p_dict: dict, q_dict: dict, z_dict: dict):
    clause_equations = []
    n_c = len(m_dict) + int(np.ceil(len(m_dict)/2)) - 1
    
    for i in range(n_c): #creating clauses, from 0 to number of clauses
        current_clause = 0
        for j in range(i+1):  
            current_clause += q_dict.get(j, 0)*p_dict.get(i-j, 0)
        
        for j in range(i+1):
            current_clause += z_dict.get((j, i), 0)
        
        current_clause -= m_dict.get(i, 0) #subtracting m_i into the clause
            
        for j in range(1, n_c+1): 
            current_clause -= (2**j)*z_dict.get((i, i+j), 0)

        #convert to symbolic logic, if the clause is not currently not symbolic
        if type(current_clause) == int:
            current_clause = sympify(current_clause) #check version of sympy for sypify

        clause_equations.append(current_clause)
    
    return clause_equations


def simplifying_clauses(clauses:list ):
    # Apply preproccessing rules (functions)
    return
    

print(setup_binaries(143))









