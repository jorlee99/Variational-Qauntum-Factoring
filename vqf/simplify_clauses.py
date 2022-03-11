import numpy as np
from sympy import Symbol, Sum, sympify, Add, Mul, Pow, Number


"""
This module implements section II in part B
"""

def format_for_preprocessing_rules(clause, known_terms):
    """
    SIMPLIFIES CLAUSES INTO FORMAT OF PREPROCESSING RULES
    ref: simplify_clause()
    """
    simplified_clause = clause.subs(known_terms).expand()
    print(simplified_clause.func)
    # map our terms to known bits
    known_terms = {}
    known_terms = rule_1(clause, known_terms)
    known_terms = rule_2(clause, known_terms)
    known_terms = rule_3(clause, known_terms)
    known_terms = rule_4(clause, known_terms)
    known_terms = rule_5(clause, known_terms)

    return


def rule_1(clause, known_terms):
    """
    Applying Rule 1 from Equiation 5
    x * y - 1 = 0 -> x = y = 1
    """
    num_args = len(clause.args)
    variables = list(clause.free_symbols)
    num_vars = len(variables)
    
    if num_args == 2 and num_vars == 2 and clause.func == Add:
        x, y = variables[0], variables[1]
        if (x * y - 1) == clause:
            known_terms[x] = 1
            known_terms[y] = 1
    return known_terms

def rule_2(clause, known_terms):
    """
    Applying Rule 2 from Equation 5
    x + y - 1 = 0 -> x * y = 0
    """
    variables = list(clause.free_symbols)

    if(len(variables) != 2):
        return known_terms

    x, y = variables[0], variables[1]
    rule =  x + y - 1
    if (len(variables) == 2):
        if(clause.func == Add and len(clause.args) == 3):
            if (clause == rule):
                known_terms[x*y] = 0
                # if 'p' in str(x):
                #     known_terms[y] = 1-x
                # else:
                #     known_terms[x] = 1-y
    return known_terms

def rule_3(clause, known_terms):
    """
    Applying Rule 3 from Equation 5
    a - b * x = 0 -> x = 1
    """
    print(clause.func)
    print(clause.args)
    # Check that the clause is adding two terms and that the second term is a product of two terms
    if clause.func == Add and len(clause.args) == 2:
        print(clause.args[1].args[0].free_symbols)
        # Check that the first term is a constant "a" and the second term is a constant "b" times a variable "x"
        if len(clause.args[0].free_symbols) == 0 and clause.args[1].func == Mul and len(clause.args[1].args[0].free_symbols) == 0:
            a = clause.args[0]
            b = clause.args[1].args[0]
            # Check that a and b are positive, or both negative (you can factor out the negative from both)
            if (a > 0 and b < 0) or (b > 0 and a < 0):
                x = clause.args[1] / b
                known_terms[x] = 1

    return known_terms


#No idea if this is working, need help to review with
def rule_4(clause, known_terms):
    """
    Check clause is a sum
    Check every term is not a constant
    """
    # Check if this is a summation. If the function is not adding, we cannot apply this rule
    if clause.func == Add:                  
        # Check that there are no constants, otherwise return
        for term in clause.args:                
            if len(term.free_symbols) == 0:
                return known_terms

            for i in range(len(term.args)):
                if(len(term.args[i].free_symbols) == 0):
                    if term.args[i]<0:
                        return known_terms

        # Apply rule 4
        for term in clause.args:
            known_terms[term] = 0
            
    return known_terms

def rule_5(clause, known_terms):
    # Applying Rule 5 from Equation 5                    #expressions that will be appended 
    if clause.func == Add:                  #checking if this is a summation. If the function is not adding, we cannot apply this rule
        a = 0
        num_vars = len(clause.free_symbols)
        print("hi")
        for term in clause.args:
            if term.free_symbols == 0:
                a -= term
            
            
        print(a)
        if (num_vars - a) == 0 and a > 0:
            for term in clause.args:
                if term.free_symbols != 0:
                    known_terms[term] = 1          #applying rule 5
            
    return known_terms


test_clause_equation1 = Symbol("p_4") + Symbol("q_2") + Symbol("a_3") - 2
print(rule_5(test_clause_equation1, {}))

# test_clause_equation2 = Symbol("q_4") + Symbol("p_2") - 1

# print(rule_4(test_clause_equation2, {}))