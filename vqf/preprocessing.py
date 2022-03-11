from sympy import Symbol, Sum, sympify, Add, Mul, Pow, Number
import pennylane as qml
from pennylane import numpy as np


def setup_binaries(m):
    m_bin = bin(m)[2:][::-1]
    n_m = n_p = len(m_bin)
    n_q = int(np.ceil(n_m/2))
    n_c = n_p + n_q - 1
    m_dict, p_dict, q_dict, z_dict = [{} for _ in range(4)]
    
    for i, val in enumerate(m_bin):
        m_dict[i] = int(val)
    
    p_dict[0] = 1
    for i in range(1, n_p):
        p_dict[i] = Symbol('p_' + str(i))
    
    q_dict[0] = 1
    for i in range(1, n_q):
        q_dict[i] = Symbol('q_' + str(i))

    for i in range(n_m):
        for j in range(1, i):
            z_dict[(j,i)] = Symbol('z_' + str(j) + '_' + str(i))
    
    return m_dict, p_dict, q_dict, z_dict

def max_sum_of_clause(clause):
    """
    Calculates maximum sum that can be achieved for given clause.
    """
    max_sum = 0

    if clause.func == Add:
        for term in clause.args:
            if isinstance(term, Number):
                max_sum += int(term)
            elif term.func == Symbol:
                max_sum += 1
            elif term.func == Mul:
                if isinstance(term.args[0], Number) and term.args[0] > 0:
                    max_sum += int(term.args[0])
                elif isinstance(term.args[0], Number) and term.args[0] < 0:
                    pass
                else:
                    max_sum += 1

    if clause.func == Mul:          
        if isinstance(clause.args[0], Number) and clause.args[0] > 0:
            max_sum += int(clause.args[0])
        else:
            max_sum += 1

    elif clause.func == Symbol:
        max_sum += 1
    return max_sum

def create_clauses(m_dict: dict, p_dict: dict, q_dict: dict, z_dict: dict): 
    clause_equations = []
    n_c = len(m_dict) + int(np.ceil(len(m_dict)/2)) - 1
    
    for i in range(n_c): #creating clauses, from 0 to number of clauses
        current_clause = 0
        for j in range(i+1):  
            current_clause += q_dict.get(j, 0)*p_dict.get(i-j, 0)

        current_clause += -m_dict.get(i, 0) #subtracting m_i into the clause

        for j in range(i+1):
            current_clause += z_dict.get((j, i), 0)

        if type(current_clause) == int:
            current_clause = sympify(current_clause) #check version of sympy for sypify

        # Truncate end summation term by comparing if 2^j > max_sum
        max_sum = max_sum_of_clause(current_clause)
        max_carry = int(np.floor(np.log2(max_sum))) if max_sum > 0 else 0
     
        for j in range(i + max_carry + 1, n_c): # remove any carries above max carry bit
            z_dict[(i, j)] = 0
        
        for j in range(1, n_c): 
            current_clause += -(2**j)*z_dict.get((i, i+j), 0)

        if current_clause != 0:
            clause_equations.append(current_clause)

    
    return clause_equations


def simplifying_clauses(clauses:list ):
    # Apply preproccessing rules (functions)
    known_expressions = {}
    counter = 0
    for clause in clauses:
        clause = format_for_preprocessing_rules(clause, known_expressions)
    return

# m_dict, p_dict, q_dict, z_dict = setup_binaries(143)
# clause_equations = create_clauses(m_dict, q_dict, p_dict, z_dict)
# known = []
# print("clause equations : \n")
# for i in range(len(clause_equations)):
#     print(clause_equations[i], "\n")
#     print(clause_equations[i].args)
#     for term in [clause_equations[i]]:
#         print(term,"\n")

# print(createCostHam(clause_equations))












