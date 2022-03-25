import numpy as np
import sympy as sp
from preprocessing import *
from ClauseToHamiltonian import *
from optimization import *
import pennylane as qml

clauses = [0, 0, 0, 0, 0, 0, - Symbol("q_1")*Symbol("q_2") + Symbol("q_1"), 0]
map,wires = quantizeMap(clauses)
print("Map",map)
coeffs,obs = createFactoringHam(clauses,map)
print(coeffs)
print(obs)
Hamiltonian = qml.Hamiltonian(coeffs,obs)
print(Hamiltonian)
print(numpyBFGSOptimizer([0,0],Hamiltonian,wires))
