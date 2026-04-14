import numpy as np
from sympy import Symbol, sympify, Add, Mul, Number, Pow


class Preprocessing:
    """
    Performs classical preprocessing to obtain a list of simplified clauses used for vqf
    """

    def __init__(self, m, known_n_p=None, known_n_q=None):
        """
        Initializes m, p, q, z and clauses

        Args:
            m (int): number to factor
            known_n_p (int): binary bit length of n_p
            known_n_q (int): binary bit legnth of n_q

        """
        self.m_val = m
        m_bin = format(m, "b")  
        n_m = len(m_bin)
        self.knownFlag = 1 if known_n_p else 0
        self.n_p = known_n_p if known_n_p else len(m_bin)
        self.n_q = known_n_q if known_n_q else int(np.ceil(n_m / 2))

        if self.n_q > self.n_p:
            self.n_p, self.n_q = self.n_q, self.n_p

        self.m = {i: int(val) for (i, val) in enumerate(m_bin[::-1])}
        self.p = {i: Symbol("p_" + str(i)) if i != 0 else 1 for i in range(self.n_p)}
        self.q = {i: Symbol("q_" + str(i)) if i != 0 else 1 for i in range(self.n_q)}
        self.z = {
            (j, i): Symbol("z_" + str(j) + "_" + str(i)) for i in range(n_m) for j in range(1, i)
        }

        if (known_n_p and known_n_q):
            self.p[self.n_p-1] = 1
            self.q[self.n_q-1] = 1
            self.p[0] = 1
            self.q[0] = 1
            

        self.clauses = []
        self.known_terms = {}

    def apply_preprocessing(self):
        '''
        Apply rules to simplify clauses

        Returns: 
        self.p (Dict) = Updated dictionary holding all the bits of p 
        self.q (Dict) = Updated dictionary holding all the bits of q
        self.z (Dict) = Updated dictionary holding all carry bits
        self.clauses (List) = List holding symbol equations
        '''
        self.create_clauses()
        self.simplify_clauses()
        return self.p, self.q, self.z, self.clauses

    def _max_sum(self, clause):
        """
        Calculates maximum number of carry bits for given clause.

        Args; clause (List): list of current clauses

        Return: max_sum (int): max possible sum using all bits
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
        '''Apply preproccessing rules to get p, q, z values'''
        clauses = []

        while clauses != self.clauses:
            clauses = self.clauses.copy()

            for clause_idx in range(len(self.clauses)):
                clause = clauses[clause_idx]
                clause_simplified = False

                while not clause_simplified:
                    self.trivial_relation_1(clause_idx)
                    self.trivial_relation_2(clause_idx)
                    self.trivial_relation_3(clause_idx)
                    self.trivial_relation_4(clause_idx)
                    self.rule_1(clause_idx)
                    self.rule_2(clause_idx)
                    self.rule_3(clause_idx)
                    self.rule_4(clause_idx)
                    self.rule_5(clause_idx)
                    if clause == self.clauses[clause_idx]:
                        clause_simplified = True
                    else:
                        clause = self.clauses[clause_idx]

        # Get simplified clauses
        for var in self.known_terms:
            if(self.known_terms[var] != 0 and self.known_terms[var] != 1 and ("z" not in str(var))):
                self.clauses.append(self.known_terms[var]-var)

        self.clauses = [clause for clause in self.clauses if clause != 0]

        
            

    def apply_rule(self, clause, known_terms, rule_name):
        '''
        Apply the given rule  by updating the known terms

        Args: known_terms (Dict): Dictinary of known values for a bit
        '''
        self.known_terms.update(known_terms)
        for i in range(len(self.clauses)):
            self.clauses[i] = self.clauses[i].subs(self.known_terms).expand()

    def print_info(self):
        '''
        Print out current status
        '''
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
        '''Update dictionaires if value is known'''
        for term, val in self.known_terms.items():
            if term.func == Symbol:
                if "p" in str(term):
                    i = int(str(term).split("_")[1])
                    self.p.update({i: val})
                elif "q" in str(term):
                    i = int(str(term).split("_")[1])
                    self.q.update({i: val})
                elif "z" in str(term):
                    j = int(str(term).split("_")[1])
                    i = int(str(term).split("_")[2])
                    self.z.update({(j, i): val})

    def trivial_relation_1(self, clause_idx=None, clause=None):
        """
        Simplifies x**2 -> x since x is binary

        Args: clause_idx (int): index of the clause number
        clause (Symbol): equation holding our unknown terms

        Returns: clauses(List) : list of current clauses
        """

        def tr1(clause):
            '''
            If a square represent x^2 = x
            '''
            known_terms = {}
            if clause.func == Pow and clause.args[0].func == Symbol:
                known_terms[clause] = clause.args[0]

            # Repeat for subterms
            for term in clause.args:
                known_terms.update(tr1(term))

            return known_terms

        if clause_idx:
            clause = self.clauses[clause_idx]
            known_terms = tr1(clause)
            self.apply_rule(clause, known_terms, "TRIVIAL 1")
        elif clause:
            known_terms = tr1(clause)
            return clause.subs(self.known_terms).expand()

    def trivial_relation_2(self, clause_idx):
        """
        Simplifies the carries

        Args: clause_idx (int): index of the clause number
        """
        clause = self.clauses[clause_idx]
        known_terms = {}

        max_sum = self._max_sum(clause)

        if clause.func == Add:
            for term in clause.args:
                # Check for negative terms that may be larger than the max sum of the clause
                if (
                    term.func == Mul
                    and isinstance(term.args[0], Number)
                    and -term.args[0] > max_sum
                    and "z" in str(term.args[1])
                ):
                    known_terms[term / term.args[0]] = 0

        self.apply_rule(clause, known_terms, "TRIVIAL 2")

    def trivial_relation_3(self, clause_idx):
        """
        Untested simplification rule based on odd coefficients of terms
        Args: clause_idx(int): index of the clause number
        """
        clause = self.clauses[clause_idx]
        known_terms = {}
        odd_coeff_terms = []

        # Create list of odd terms
        if clause.func == Add:
            for term in clause.args:
                if (
                    term.func == Symbol
                    or (isinstance(term, Number) and term % 2 == 1)
                    or (
                        term.func == Mul
                        and not (isinstance(term.args[0], Number) and term.args[0] % 2 == 0)
                    )
                ):
                    odd_coeff_terms.append(term)
        # Case where 1 odd term
        # Term must be 0 or else clause will be odd and equation cannot be satisfied (0 is even)
        # Ex. 3*p1 + 2*p_3 + 4*q_1 - 2*z_3_5
        if len(odd_coeff_terms) == 1:
            term = odd_coeff_terms[0]
            if term.func == Symbol:
                known_terms[term] = 0
            elif term.func == Mul and isinstance(term.args[0], Number):
                known_terms[term / term.args[0]] = 0
        # Case where 2 odd terms
        elif len(odd_coeff_terms) == 2:
            # Case where one of the odd terms is a number
            # Other odd term must be 1 or else clause will be odd and cannot be satisfied (0 is even)
            if isinstance(odd_coeff_terms[0], Number):
                term = odd_coeff_terms[1]
                if term.func == Symbol:
                    known_terms[term] = 1
                elif term.func == Mul:
                    for subterm in term.args:
                        if not isinstance(subterm, Number):
                            known_terms[subterm] = 1
            # Case where both odd terms are not numbers
            # Both odd terms must be the same or else clause will be odd and cannot be satisfied (0 is even)
            else:
                terms = odd_coeff_terms if "p" in str(odd_coeff_terms[0]) else odd_coeff_terms[::-1]
                for i in range(len(terms)):
                    if terms[i].func == Mul and isinstance(terms[i].args[0], Number):
                        terms[i] /= terms[i].args[0]
                known_terms[terms[0]] = terms[1]
        # Case where 3 odd terms and 1 of them are numbers
        # One of the odd terms must be 0 or else clause will be odd and cannot be satisfied
        # Ex. p_1 + q_1 + 1 + 2*z_1_2 - 4*z_2_3
        elif len(odd_coeff_terms) == 3 and isinstance(odd_coeff_terms[0], Number):
            known_terms[self.trivial_relation_1(clause=odd_coeff_terms[1] * odd_coeff_terms[2])] = 0

        self.apply_rule(clause, known_terms, "TRIVIAL 3")

    def trivial_relation_4(self, clause_idx):
        """
        Remove terms

        Args: clause_idx(int): index of the clause number
        """
        clause = self.clauses[clause_idx]
        known_terms = {}

        coeffs = []

        if clause.func == Add:
            for term in clause.args:
                if term.func == Mul and isinstance(term.args[0], Number):
                    coeffs.append(term.args[0])
                else:
                    break
            if len(coeffs) == len(clause.args):
                gcd = np.gcd.reduce(coeffs)
                self.clauses[clause_idx] /= gcd

    def rule_1(self, clause_idx):
        """
        Applying Rule 1 from Equiation 5
        x * y - 1 = 0 -> x = y = 1

        Args: clause_idx (int): index of the clause number
        """
        clause = self.clauses[clause_idx]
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
        
        Args: clause_idx (int): index of the clause number
        """
        clause = self.clauses[clause_idx]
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
                        if "p" in str(x):
                            known_terms[x] = 1 - y
                        else:
                            known_terms[y] = 1 - x

        self.apply_rule(clause, known_terms, "RULE 2")

    def rule_3(self, clause_idx):
        """
        Applying Rule 3 from Equation 5
        a - b * x = 0 -> x = 1

        Args: clause_idx (int): index of the clause number
        """
        clause = self.clauses[clause_idx]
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

        Args: clause_idx (int): index of the clause number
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
                    if term.func == Mul and isinstance(term.args[0], Number):
                        known_terms[term / term.args[0]] = 0
                    else:
                        known_terms[term] = 0
            # Check case for single term
            elif clause.func == Mul:
                if isinstance(clause.args[0], Number):
                    known_terms[clause / clause.args[0]] = 0
                else:
                    known_terms[clause] = 0
            elif clause.func == Symbol:
                known_terms[clause] = 0

            return known_terms

        clause = self.clauses[clause_idx]
        known_terms = r4(clause)

        self.apply_rule(clause, known_terms, "RULE 4")

    def rule_5(self, clause_idx):
        """
        Applying Rule 5 from Equation 5
        (Sum x_i from i = 1 to a) - a = 0 -> x_i = 1

        Args: clause_idx (int): index of the clause number
        """
        clause = self.clauses[clause_idx]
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
