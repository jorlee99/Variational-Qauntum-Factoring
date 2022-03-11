import numpy as np
from sympy import Symbol, Sum, sympify, Add, Mul, Pow, Number

def rule_1(clause, known_terms):
# Applying Rule 1 from Equiation 5
# x * y - 1 = 0 -> x = y = 1
    num_args = len(clause.args)
    variables = list(clause.free_symbols)
    num_vars = len(variables)

    print(clause.args)
    print(num_vars)
    print(variables)
    print(clause.func)

    if num_args == 2 and num_vars == 2 and clause.func == Add:
        x, y = variables[0], variables[1]
        print("bye")
        if (x * y - 1) == clause:
            known_terms[x] = 1
            known_terms[y] = 1
    return known_terms

def rule_2(clause):
# Applying Rule 2 from Equation 5
# x + y - 1 = 0 -> x * y = 0
    variables = list(clause.free_symbols)
    x, y = variables[0], variables[1]
    rule =  x + y - 1
    if (len(variables) == 2):
        if(clause.func == Add and len(clause.args) == 3):
            if (clause == rule):
                if 'p' in str(variables[0]):
                    y = 1-variables[0]
                else:
                    x = 1-variables[1]

    return x, y
test_clause_equation = Symbol("q_4")*Symbol("p_2") - 1
print(rule_1(test_clause_equation, {}))