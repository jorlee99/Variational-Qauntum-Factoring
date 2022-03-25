from sympy import Symbol, Add, Mul


def rule_1(clause):
    """
    Applying Rule 1 from Equiation 5
    x * y - 1 = 0 -> x = y = 1
    """
    known_terms = {}
    num_args = len(clause.args)
    variables = list(clause.free_symbols)
    num_vars = len(variables)

    if num_args == 2 and num_vars == 2 and clause.func == Add:
        x, y = variables[0], variables[1]
        if (x * y - 1) == clause:
            known_terms[x] = 1
            known_terms[y] = 1
    
    if known_terms:
        print(f"RULE 1 applied to {clause}. Known terms created: {known_terms}")
    
    return known_terms


def rule_2(clause):
    """
    Applying Rule 2 from Equation 5
    x + y - 1 = 0 -> x * y = 0
    """
    known_terms = {}
    variables = list(clause.free_symbols)

    if len(variables) != 2:
        return known_terms

    x, y = variables[0], variables[1]
    rule = x + y - 1
    if len(variables) == 2:
        if clause.func == Add and len(clause.args) == 3:
            if clause == rule:
                # Known info about the product
                known_terms[x * y] = 0
                # Known info about the terms
                if "q" in str(x):
                    known_terms[y] = 1 - x
                else:
                    known_terms[x] = 1 - y
                
    if known_terms:
        print(f"RULE 2 applied to {clause}. Known terms created: {known_terms}")

    return known_terms


def rule_3(clause):
    """
    Applying Rule 3 from Equation 5
    a - b * x = 0 -> x = 1
    """
    known_terms = {}

    # Check that the clause is adding two terms
    if clause.func == Add and len(clause.args) == 2:
        # Check that the first term is a constant "a"
        if len(clause.args[0].free_symbols) == 0:
            a = clause.args[0]
            # Check that second term is a constant "b" times a variable "x"
            if (
                clause.args[1].func == Mul
                and len(clause.args[1].args[0].free_symbols) == 0
                and len(clause.args[1].free_symbols) != 0
            ):
                b = clause.args[1].args[0]
            # Case where b = 1
            elif clause.args[1].func == Symbol:
                b = 1
            else:
                return known_terms

            # Check that a and b are positive, or both negative (you can factor out the negative from both)
            if (a > 0 and b < 0) or (b > 0 and a < 0):
                x = clause.args[1] / b
                known_terms[x] = 1

    if known_terms:
        print(f"RULE 3 applied to {clause}. Known terms created: {known_terms}")

    return known_terms


def rule_4(clause):
    """
    Applying Rule 4 from Equation 5
    Sum x_i = 0 -> x_i = 0
    """
    known_terms = {}

    # Check if this is a summation
    if clause.func == Add:
        # Check that there are no constants, otherwise return
        for term in clause.args:
            if len(term.free_symbols) == 0:
                return {}

            # Check there are no negative terms
            for arg in term.args:
                if len(arg.free_symbols) == 0:
                    if arg < 0:
                        return {}

        # Apply rule 4
        for term in clause.args:
            known_terms[term] = 0
    # Check case for single term
    elif clause.func == Symbol or clause.func == Mul:
        known_terms[clause] = 0
        
    if known_terms:
        print(f"RULE 4 applied to {clause}. Known terms created: {known_terms}")

    return known_terms


def rule_5(clause):
    """
    Applying Rule 5 from Equation 5
    (Sum x_i from i = 1 to a) - a = 0 -> x_i = 1
    """
    known_terms = {}

    # Checking if this is a summation. If the function is not adding, we cannot apply this rule
    if clause.func == Add:
        # Get number of summation terms and sum of constants
        a = num_vars = 0
        for term in clause.args:
            if len(term.free_symbols) == 0:
                a -= term
            else:
                num_vars += 1

        # Apply rule 5
        if num_vars == a and a > 0:
            for term in clause.args:
                if len(term.free_symbols) != 0:
                    known_terms[term] = 1
    
    if known_terms:
        print(f"RULE 5 applied to {clause}. Known terms created: {known_terms}")

    return known_terms
