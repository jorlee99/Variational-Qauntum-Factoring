# rules for preprocessing

def format_for_preprocessing_rules(clause, known_expressions):
    '''
    SIMPLIFIES CLAUSES INTO FORMAT OF PREPROCESSING RULES
    ref: simplify_clause()
    '''
    simplified_clause = clause.subs(known_expressions).expand()
    print(simplified_clause.func)

    return
    
# def apply_rule_1(clause):


#     return

# def apply_rule_2(clause):

#     return

# def apply_rule_3(clause):

#     return

# def apply_rule_4(clause):

#     return

# def apply_rule_5(clause):

#     return
    



