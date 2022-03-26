import numpy as np
import sympy as sp
from preprocessing import *
from ClauseToHamiltonian import *
# from optimization import *
import pennylane as qml

clauses = [0, 0, 0, 0, 0, 0, - Symbol("q_1")*Symbol("q_2") + Symbol("q_1"), 0]

clauses_35 = [
    - Symbol("q_1") * Symbol("q_2") + Symbol("q_1")
]

clauses_143 = [
    Symbol("p_1") + Symbol("q_1") - 1,
    Symbol("p_2") + Symbol("q_2") - 1,
    Symbol("p_2") * Symbol("q_1") + Symbol("p_1") * Symbol("q_2") - 1
]

clauses_175 = [
    Symbol("p_1") + Symbol("q_1") + Symbol("r_1") - 1,
    Symbol("p_1") * Symbol("q_1") + Symbol("q_q") * Symbol("r_1") + Symbol("p_1") * Symbol("r_1")
]
 
map, wires = quantizeMap(clauses_143)
print("Map",map)
# coeffs,obs = createFactoringHam(clauses,map)
# print(f"Coefficients: {coeffs}")
# print(f"Observables: {obs}")
# Hamiltonian = qml.Hamiltonian(coeffs,obs)
# print(f"Hamiltonian: {Hamiltonian}")
#print(numpyBFGSOptimizer([0,0],Hamiltonian,wires))
