import numpy as np
import sympy as sp
from sympy import *
from preprocessing import *
from ClauseToHamiltonian import *
from biprimes_lists import *

# from optimization import *
import pennylane as qml
from blueqat import vqe
from blueqat.pauli import qubo_bit as q
import collections

"""
Sample test cases to test against 
"""
clauses_35 = [-Symbol("q_1") * Symbol("q_2") + Symbol("q_1")]

clauses_143 = [
    Symbol("p_1") + Symbol("q_1") - 1,
    Symbol("p_2") + Symbol("q_2") - 1,
    Symbol("p_2") * Symbol("q_1") + Symbol("p_1") * Symbol("q_2") - 1,
]

clauses_175 = [
    Symbol("p_1") + Symbol("q_1") + Symbol("r_1") - 1,
    Symbol("p_1") * Symbol("q_1") + Symbol("q_1") * Symbol("r_1") + Symbol("p_1") * Symbol("r_1"),
]

clauses_291311 = [
    Symbol("p_1") + Symbol("q_1") - 1,
    Symbol("p_2") + Symbol("q_2") - 1,
    Symbol("p_5") + Symbol("q_5") - 1,
    Symbol("p_1") * Symbol("q_2") + Symbol("q_1") * Symbol("p_2") - 1,
    Symbol("p_2") * Symbol("q_5") + Symbol("q_2") * Symbol("q_5"),
    Symbol("p_5") * Symbol("q_1") + Symbol("q_5") * Symbol("p_1") - 1,
]

hamiltonianBQ_143 = (
    -3 * q(0)
    - q(1)
    - q(2)
    + 2 * q(0) * q(2)
    - 3 * q(1) * q(2)
    + 2 * q(0) * q(1) * q(2)
    - 3 * q(3)
    + q(0) * q(3)
    + 2 * q(1) * q(3)
    + 2 * q(1) * q(2) * q(3)
)
hamiltonianBQ_175 = (
    2 * q(0) * q(1)
    + 6 * q(0) * q(1) * q(2)
    + 2 * q(0) * q(2)
    + 2 * q(1) * q(2)
    - q(0)
    - q(1)
    - q(2)
)
hamiltonianBQ_new143 = (
    2 * q(0) * q(1) * q(2) * q(3)
    + 2 * q(0) * q(2)
    - q(0) * q(3)
    - q(0)
    - q(1) * q(2)
    + 2 * q(1) * q(3)
    - q(1)
    - q(2)
    - q(3)
)
hamiltonianBQ_35 = q(0) - q(0) * q(1)

"""
End of sample cases
"""

"""
BEGINNING OF MAIN SCRIPT

HOW TO USE MAIN SCRIPT:
    args:
        m: number to factor
        n_p: (optional) binary bit length of p
        n_q: (optional) binary bit length of q
    
    1. enter number to factor 
"""

# enter number to factor here
m = 32
n_p = None
n_q = None


# or use a premade test case from biprimes_lists.py (these include np and nq)
m, n_p, n_q = test_factors["factor_33667"]

# Create preprocessing object
number = Preprocessing(m, n_p, n_q)
# apply preprocessing routine
number.apply_preprocessing()

# apply routine to get Coefficients
Holder = get_qubo_coeffs(number.clauses)

"""
-sub routine to replace all symbolic binary variables (p_n & q_n) to q(n)
-q(n) is qubo_bit from blueqat
"""
SymbolDict = {}
index = 0
# populate our dictionary to keep track of unknown binary variables (p_n, q_n, z_n)
for variable in list(Holder.free_symbols):
    symbolValue = str(variable)
    if symbolValue not in SymbolDict.keys():
        SymbolDict[symbolValue] = index
        index += 1
print(SymbolDict)
# replace all p_n, q_n, z_n with respective qubo_bit, q(n)
for variable in list(Holder.free_symbols):
    Holder = Holder.subs(variable, str("q(" + str(SymbolDict.get(str(variable))) + ")"))
print("Holder val is ", Holder)
string_holder = str(Holder)

# evaluate the blueqat qubo_bit function from the created string
hamiltonianFromString = eval(string_holder)

# if our holder clause is 0, then there are no unknown binary variables, able to factor m without using quantum
if Holder != 0:
    step = 4
    # run qaoa
    result = vqe.Vqe(vqe.QaoaAnsatz(hamiltonianFromString, step)).run()
    resultCleanUp(result, number, SymbolDict)
else:
    print("solved without using quantum")
