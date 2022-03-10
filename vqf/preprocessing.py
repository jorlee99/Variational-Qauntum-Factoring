import numpy as np
from sympy import Symbol, Sum, sympify
from simplify_clauses import *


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
        p_dict[i] = Symbol('p_' + str(i))
        
    for i in range(n_q):
        q_dict[i] = Symbol('q_' + str(i))

    for i in range(n_c + 1):
        for j in range(i):
            if i != j and j != 0 and i < n_m:
                z_dict[(j,i)] = Symbol('z_' + str(j) + '_' + str(i))

    p_dict[0] = p_dict[n_p-1] = 1
    q_dict[0] = q_dict[n_q-1] = 1
    
    print('m_dict: \n')
    for i in range(len(m_dict)):
        print(m_dict[i],"\n")
    print('p_dict: \n')
    for i in range(len(p_dict)):
        print(p_dict[i],"\n")
    print('q_dict: \n')
    for i in range(len(q_dict)):
        print(q_dict[i],"\n")
    print('z_dict: \n')
    print(z_dict)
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
        
        current_clause += -m_dict.get(i, 0) #subtracting m_i into the clause
            
        for j in range(1, n_c+1): 
            current_clause -= (2**j)*z_dict.get((i, i+j), 0)

        #convert to symbolic logic, if the clause is not currently not symbolic
        if type(current_clause) == int:
            current_clause = sympify(current_clause) #check version of sympy for sypify

        clause_equations.append(current_clause)
    
    return clause_equations


def simplifying_clauses(clauses:list ):
    # Apply preproccessing rules (functions)
    known_expressions = {}
    counter = 0
    for clause in clauses:
        clause = format_for_preprocessing_rules(clause, known_expressions)
    return

m_dict, q_dict, p_dict, z_dict = setup_binaries(143)
clause_equations = create_clauses(m_dict, q_dict, p_dict, z_dict)

print("clause euqations : \n")
for i in range(len(clause_equations)):
    print(clause_equations[i], "\n")
print(simplifying_clauses(clause_equations))









