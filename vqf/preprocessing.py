from pennylane import numpy as np
from sympy import Symbol, sympify, Add, Mul, Number, srepr, Pow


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
        self.known_terms = {}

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
                self.clauses.append(current_clause)

    def simplify_clauses(self):
        # Apply preproccessing rules (functions)
        clauses = []

        while clauses != self.clauses:
            clauses = self.clauses.copy()

            for clause_idx in range(len(self.clauses)):
                self.trivial_relation_1(clause_idx)
                self.trivial_relation_2(clause_idx)
                self.trivial_relation_3(clause_idx)
                self.rule_1(clause_idx)
                self.rule_2(clause_idx)
                self.rule_3(clause_idx)
                self.rule_4(clause_idx)
                self.rule_5(clause_idx)

    def apply_rule(self, clause, known_terms, rule_name):
        unsimplified_clauses = self.clauses.copy()
        self.known_terms.update(known_terms)
        for i in range(len(self.clauses)):
            self.clauses[i] = self.clauses[i].subs(self.known_terms).expand()

        if known_terms:
            print(f"{rule_name} applied to {clause}. Known terms created: {known_terms}")
        
        if unsimplified_clauses != self.clauses:
            self.print_info()

    def print_info(self):
        print("Known terms:")
        for (term, val) in self.known_terms.items():
            print(f"{term} = {val}")

        print("Simplified clauses:")
        for clause in self.clauses:
            print(clause)

        self.update_p_q_z()
        print(f"Updated p: \n{self.p}")
        print(f"Updated q: \n{self.q}")
        print(f"Updated z: \n{self.z}\n")

    def update_p_q_z(self):
        # Update dictionaires if value is known
        for term, val in self.known_terms.items():
            if term.func == Symbol:
                if 'p' in str(term):
                    i = int(str(term).split('_')[1])
                    self.p.update({i: val})
                elif 'q' in str(term):
                    i = int(str(term).split('_')[1])
                    self.q.update({i: val})
                elif 'z' in str(term):
                    j = int(str(term).split('_')[1])
                    i = int(str(term).split('_')[2])
                    self.z.update({(j, i): val})

    def trivial_relation_1(self, clause_idx=None, clause=None):
        """
        Simplifies x**2 -> x since x is binary
        """
        def tr1(clause):
            # Simplify
            known_terms = {}
            if clause.func == Pow:
                known_terms[clause] = clause.args[0]

            # Repeat for subterms
            for term in clause.args:
                known_terms.update(tr1(term))

            return known_terms

        if clause_idx:
            clause = self.clauses[clause_idx].copy()
            known_terms = tr1(clause)
            self.apply_rule(clause, known_terms, "TRIVIAL 1")
        elif clause:
            known_terms = tr1(clause)
            return clause.subs(self.known_terms).expand()

    def trivial_relation_2(self, clause_idx):
        """
        Simplifies the carries
        """
        clause = self.clauses[clause_idx].copy()
        known_terms = {}

        max_sum = self._max_sum(clause)

        if clause.func == Add:
            for term in clause.args:
                # Check for negative terms that may be larger than the max sum of the clause
                if term.func == Mul and isinstance(term.args[0], Number) and -term.args[0] > max_sum:
                    known_terms[term / term.args[0]] = 0

        self.apply_rule(clause, known_terms, "TRIVIAL 2")
    
    def trivial_relation_3(self, clause_idx):
        """
        Currently hardcodes some simplification
        """
        clause = self.clauses[clause_idx].copy()

        known_terms = {}
  
        if clause == Symbol("p_2") + Symbol("q_2") - 2*Symbol("z_2_3"): #hardcoding symplifying a clause
            known_terms[Symbol("p_2")] = Symbol("q_2")
            known_terms[Symbol("z_2_3")] = Symbol("q_2")

        if clause == Symbol("p_3") + 2*Symbol("q_2") - 2*Symbol("z_3_4"): #hardcoding symplifying a clause
            known_terms[Symbol("p_3")] = 0
            known_terms[Symbol("z_3_4")] = Symbol("q_2")

        if clause == Symbol("p_4") + 2*Symbol("q_2") - 2*Symbol("z_4_5"): #hardcoding symplifying a clause
            known_terms[Symbol("p_4")] = 0
            known_terms[Symbol("z_4_5")] = Symbol("q_2")

        if clause == Symbol("p_4") + Symbol("q_2")**2 + Symbol("q_2") - 2*Symbol("z_4_5"): #hardcoding symplifying a clause
            known_terms[Symbol("p_4")] = 0
            known_terms[Symbol("q_2")] = Symbol("z_4_5")

        self.apply_rule(clause, known_terms, "TRIVIAL 3")

    def trivial_relation_4(self, clause_idx):
        """
        Untested simplification rule
        """
        known_terms = {}
        odd_terms = []


        # Determine odd/even terms
        if clause.func == Add:
            pass

        # Case where 1 odd term
        # Ex. p1 + 2*p_3 + 4*q_1 - 2*z_3_5
        

        # Case where 2 odd terms

        # Case where 3 odd terms and only 1 of them are numbers
        # Ex. p_1 + q_1 + 1 + 2*z_1_2 - 4*z_2_3
        if len(odd_terms) == 3 and isinstance(odd_terms.args[0], Number):
            term = self.trivial_relation_1(term=odd_terms.args[1] * odd_terms.args[2])
            known_terms[term] = 0

        self.apply_rule(clause, known_terms, "TRIVIAL 4")

    def rule_1(self, clause_idx):
        """
        Applying Rule 1 from Equiation 5
        x * y - 1 = 0 -> x = y = 1
        """
        clause = self.clauses[clause_idx].copy()
        known_terms = {}
        num_args = len(clause.args)
        variables = list(clause.free_symbols)
        num_vars = len(variables)

        if num_args == 2 and num_vars == 2 and clause.func == Add:
            x, y = variables[0], variables[1]
            if (x * y - 1) == clause:
                known_terms[x] = 1
                known_terms[y] = 1
        
        self.apply_rule(clause, known_terms, "RULE 1")

    def rule_2(self, clause_idx):
        """
        Applying Rule 2 from Equation 5
        x + y - 1 = 0 -> x * y = 0
        """
        clause = self.clauses[clause_idx].copy()
        known_terms = {}
        variables = list(clause.free_symbols)

        if len(variables) == 2:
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

        self.apply_rule(clause, known_terms, "RULE 2")

    def rule_3(self, clause_idx):
        """
        Applying Rule 3 from Equation 5
        a - b * x = 0 -> x = 1
        """
        clause = self.clauses[clause_idx].copy()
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
                # Hacky way to make sure known terms aren't generated
                else:
                    b = 0

                # Check that a and b are positive, or both negative (you can factor out the negative from both)
                if (a > 0 and b < 0) or (b > 0 and a < 0):
                    x = clause.args[1] / b
                    known_terms[x] = 1

        self.apply_rule(clause, known_terms, "RULE 3")

    def rule_4(self, clause_idx):
        """
        Applying Rule 4 from Equation 5
        Sum x_i = 0 -> x_i = 0
        """
        def r4(clause):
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

            return known_terms
        
        clause = self.clauses[clause_idx].copy()
        known_terms = r4(clause)

        self.apply_rule(clause, known_terms, "RULE 4")

    def rule_5(self, clause_idx):
        """
        Applying Rule 5 from Equation 5
        (Sum x_i from i = 1 to a) - a = 0 -> x_i = 1
        """
        clause = self.clauses[clause_idx].copy()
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

        self.apply_rule(clause, known_terms, "RULE 5")
    

# print("_______________________________________________________________________________________________________________________________________________________________________")
# preprocessing = Preprocessing(35)
# preprocessing.create_clauses()
# clauses = preprocessing.clauses
# print("Unsimplified clauses:")
# for clause in clauses:
#     print(clause)
# preprocessing.simplify_clauses()
