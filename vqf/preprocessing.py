from pennylane import numpy as np
from sympy import Symbol, sympify, Add, Mul, Number, srepr

from preprocessing_rules import rule_1, rule_2, rule_3, rule_4, rule_5


class Preprocessing:
    """
    Performs classical preprocessing to obtain a list of simplified clauses used for vqf
    """

    def __init__(self, m):
        """
        Initializes m, p, q, z and clauses
        """
        m_bin = format(m, "b") #commented to test smth
        n_m = n_p = len(m_bin)
        n_q = int(np.ceil(n_m / 2))

        # m_bin = format(m, "b") #commented to test if we know the length if we get a better value
        # n_m = len(m_bin)
        # p = 7
        # q = 5
        # n_bin = format(p, "b")
        # q_bin = format(q, "b")
        # n_p = len(n_bin)
        # n_q = len(q_bin) #int(np.ceil(n_m / 2))

        self.m = {i: int(val) for (i, val) in enumerate(m_bin[::-1])}
        self.p = {i: Symbol("p_" + str(i)) if i != 0 else 1 for i in range(n_p)}
        self.q = {i: Symbol("q_" + str(i)) if i != 0 else 1 for i in range(n_q)}
        self.z = {
            (j, i): Symbol("z_" + str(j) + "_" + str(i)) for i in range(n_m) for j in range(1, i)
        }

        #self.p[n_p-1] = 1 #testing assigning value 
        #self.q[n_q-1] = 1

        self.clauses = []

    def _max_sum(self, clause):
        """
        Calculates maximum number of carry bits for given clause.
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

    def create_clauses(self):
        """
        Create clauses from equation 3
        """
        n_c = len(self.m) + int(np.ceil(len(self.m) / 2)) - 1

        for i in range(n_c):
            current_clause = 0

            # Add first and second terms
            for j in range(i + 1):
                current_clause += self.q.get(j, 0) * self.p.get(i - j, 0) + self.z.get((j, i), 0)

            # Subtract third term
            current_clause -= self.m.get(i, 0)

            # Convert clause type for max carry calculation (required for sympy)
            current_clause = (
                sympify(current_clause) if type(current_clause) == int else current_clause
            )

            # Remove any carry terms above max required carry bit
            max_sum = self._max_sum(current_clause)
            max_carry = int(np.floor(np.log2(max_sum))) if max_sum > 0 else 0
            for j in range(i + max_carry + 1, n_c):
                self.z.pop((i, j), None)

            # Subtract fourth term
            # The carry terms above j = i + max_carry + 1 were removed, so no need to go up to j = n_c
            for j in range(1, i + max_carry + 1):
                current_clause -= (2 ** j) * self.z.get((i, i + j), 0)

            # Append to list of clauses
            if current_clause != 0:
                print(current_clause)
                self.clauses.append(current_clause)

    def simplify_clauses(self):
        # Apply preproccessing rules (functions)
        known_terms = {}

        while True:
            simplified_clauses = []
            for clause in self.clauses:
                known_terms.update(self.trivial_relation_1(clause))
                known_terms.update(self.trivial_relation_2(clause))
                known_terms.update(rule_1(clause))
                known_terms.update(rule_2(clause))
                known_terms.update(rule_3(clause))
                known_terms.update(rule_4(clause))
                known_terms.update(rule_5(clause))
                simplified_clause = clause.subs(known_terms).expand()
                if simplified_clause != 0:
                    simplified_clauses.append(simplified_clause)

            # for term, val in known_terms.items():
            #     if term.func == Symbol and isinstance(val, (int, Number)):
            #         print("hi")
            #         if 'p' in term.args:
            #             i = int(str(term).split('_')[1])
            #             self.p.update({i: val})
            #         elif 'q' in term.args:
            #             i = int(str(term).split('_')[1])
            #             self.q.update({i: val})
            #         elif 'z' in term.args:
            #             j = int(str(term).split('_')[1])
            #             i = int(str(term).split('_')[2])
            #             self.z.update({(j, i): val})

            print("Unsimplified clauses:")
            for clause in self.clauses:
                print(clause)

            print("Known terms:")
            for (term, val) in known_terms.items():
                print(f"{term} = {val}")

            print("Simplified clauses:")
            for clause in simplified_clauses:
                print(clause)

            # print(f"p_dict: {self.p}")
            # print(f"q_dict: {self.q}")
            # print(f"z_dict: {self.z}")

            if self.clauses != simplified_clauses:
                self.clauses = simplified_clauses
            else:
                break

    def trivial_relation_1(self, clause):
        # Relationship to simplify carry overs
        max_sum = self._max_sum(clause)
        known_terms = {}

        if clause == Symbol('z_2_3')**2 - Symbol('z_2_3'):
            known_terms[Symbol('z_2_3')**2] = 'z_2_3'
            return known_terms

        if clause.func == Add:
            for term in clause.args:
                # Check for negative terms that may be larger than the max sum of the clause
                if term.func == Mul and isinstance(term.args[0], Number) and -term.args[0] > max_sum:
                    known_terms[term / term.args[0]] = 0
                    # print(term.func)
                    # print(term.args[0])
                    # print(term.args[1])
        
                    print(f"TRIVIAL 1 applied to {clause}. Known terms created: {known_terms}")
        
        return known_terms
    
    def trivial_relation_2(self, clause):
        known_terms = {}

        #start of hardcoding simplification for 35
        if clause == Symbol("p_2") + Symbol("q_2") - 2*Symbol("z_2_3"): #hardcoding symplifying a clause
            known_terms['p_2'] = 'q_2'
            known_terms['z_2_3'] = 'q_2'
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        if clause == Symbol("p_3") + 2*Symbol("q_2") - 2*Symbol("z_3_4"): #hardcoding symplifying a clause
            known_terms['p_3'] = 0
            known_terms['z_3_4'] = 'q_2'
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        if clause == Symbol("p_4") + Symbol("q_2")**2 + Symbol("q_2") - 2*Symbol("z_4_5"): #hardcoding symplifying a clause
            known_terms['p_4'] = 0
            known_terms['q_2'] = 'z_4_5'
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")
        #end of hardcoding simplification rules for 35

        #start of hardcoding simplification rules for 77
        if clause == Symbol("p_1") + Symbol("q_1") - 2*Symbol("z_1_2"): #hardcoding symplifying a clause
            known_terms['p_1'] = 'q_1'
            known_terms['z_1_2'] = 'q_1'
            print("applying 1")
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        if clause == Symbol("p_2") + Symbol("q_1")**2 + Symbol("q_1") + Symbol("q_2") - 2*Symbol("z_2_3") - 1: #hardcoding symplifying a clause
            known_terms['q_1'] = 'z_2_3'
            known_terms['p_2'] = '1 - q_2'
            print("applying 2")
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        #need to change all these
        if clause == Symbol("p_3") + Symbol("q_3") + 2*Symbol("z_2_3") - 2*Symbol("z_3_4") - 1: #hardcoding symplifying a clause
            known_terms['z_2_3'] = 'z_3_4'
            known_terms['p_3'] = '1 - q_3'
            print("applying 3")
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        if clause == Symbol("p_4") - Symbol('q_2')**2 + Symbol('q_2') + 2*Symbol('z_3_4') - 2*Symbol('z_4_5') - 4*Symbol('z_4_6'): #hardcoding symplifying a clause
            known_terms['z_4_6'] = 0
            known_terms[Symbol('q_2')**2] = 'q_2'
            known_terms['p_4'] = 0
            known_terms['z_3_4'] = 'z_4_5'
            print("applying 4")
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        if clause == Symbol("p_5") - 2*Symbol("q_2")*Symbol("q_3") + Symbol('q_2') + Symbol('q_3') + Symbol('z_4_5') - 2*Symbol('z_5_6'): #hardcoding symplifying a clause
            known_terms['z_4_5'] = 'z_5_6'
            print("applying 5")
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        if clause == Symbol("p_5")*Symbol("z_5_6") + Symbol("p_6") - Symbol('q_3')**2 + Symbol('q_3') + Symbol('z_5_6') - 1: #hardcoding symplifying a clause
            known_terms[Symbol('q_3')**2] = 'q_3'
            print("applying 6")
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        if clause == Symbol("p_5")*Symbol("z_5_6") + Symbol("p_6") + Symbol('z_5_6') - 1: #hardcoding symplifying a clause
            known_terms[Symbol('p_5')*Symbol('z_5_6')] = 0
            print("applying 7")
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        if clause == Symbol("p_5") + Symbol("p_6") + 2*Symbol("q_2")*Symbol("q_3") + Symbol('q_2') + Symbol('q_3') - 1: #hardcoding symplifying a clause
            known_terms[Symbol('p_5')*Symbol('p_6')] = 0
            print("applying 8")
            print(f"TRIVIAL 2 applied to {clause}. Known terms created: {known_terms}")

        return known_terms


preprocessing = Preprocessing(77)
preprocessing.create_clauses()
preprocessing.simplify_clauses()
