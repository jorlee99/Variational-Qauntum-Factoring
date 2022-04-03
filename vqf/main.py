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
    Symbol("p_1") * Symbol("q_1") + Symbol("q_1") * Symbol("r_1") + Symbol("p_1") * Symbol("r_1")
]

clauses_291311 = [
    Symbol("p_1") + Symbol("q_1") - 1,
    Symbol("p_2") + Symbol("q_2") - 1,
    Symbol("p_5") + Symbol("q_5") - 1,
    Symbol("p_1")*Symbol("q_2") + Symbol("q_1")*Symbol("p_2") - 1,
    Symbol("p_2")*Symbol("q_5") + Symbol("q_2")*Symbol("q_5"),
    Symbol("p_5")*Symbol("q_1") + Symbol("q_5")*Symbol("p_1") - 1


]

clauses_long = [
    Symbol("p_3") - 2*Symbol("q_1")*Symbol("q_2") + Symbol("q_1") + Symbol("q_2") + Symbol("q_3") - 2*Symbol("z_3_4") - 1,
    Symbol("p_3")*Symbol("q_1") + Symbol("p_4") - Symbol("q_1")*Symbol("q_3") + Symbol("q_3") + Symbol("z_3_4") - 2*Symbol("z_4_5") - 4*Symbol("z_4_6"),
    Symbol("p_3")*Symbol("q_2") + Symbol("p_4")*Symbol("q_1") + Symbol("p_5") - Symbol("q_2")*Symbol("q_3") + Symbol("q_3") + Symbol("z_4_5") - 2*Symbol("z_5_6") - 4*Symbol("z_5_7"),
    Symbol("p_3")*Symbol("q_3") + Symbol("p_4")*Symbol("q_2") + Symbol("p_5")*Symbol("q_1") + Symbol("p_6") + Symbol("z_4_6") + Symbol("z_5_6") - 2 * Symbol("z_6_7"),
    Symbol("p_4")*Symbol("q_3") + Symbol("p_5")*Symbol("q_2") + Symbol("p_6")*Symbol("q_1") + Symbol("p_7") + Symbol("z_5_7") + Symbol("z_6_7") - 1,
    Symbol("p_5")*Symbol("q_3") + Symbol("p_6")*Symbol("q_2") + Symbol("p_7")*Symbol("q_1"),
    Symbol("p_6")*Symbol("q_3") + Symbol("p_7")*Symbol("q_2"),
    Symbol("p_7")*Symbol("q_3")
]


# print(" the \r\n", getHamiltonianCoeffs(clauses_143), " is holder\r\n")

m, n_p, n_q = test_factors["factor_21"]

number = Preprocessing(143)
number.apply_preprocessing()

Holder = getHamiltonianCoeffs(number.clauses)

SymbolDict = {}
index = 0
for variable in list(Holder.free_symbols):
    symbolValue = str(variable)
    if (symbolValue not in SymbolDict.keys()):
        SymbolDict[symbolValue] = index
        index+=1
print(SymbolDict)
for variable in list(Holder.free_symbols):
    Holder = Holder.subs(variable, str('q('+str(SymbolDict.get(str(variable)))+')'))
print("Holder val is ",Holder)
string_holder = str(Holder)

hamiltonianFromString = eval(string_holder)


hamiltonianBQ_143 = -3*q(0)-q(1)-q(2)+2*q(0)*q(2)-3*q(1)*q(2)+2*q(0)*q(1)*q(2)-3*q(3)+q(0)*q(3)+2*q(1)*q(3)+2*q(1)*q(2)*q(3)
hamiltonianBQ_175 = 2*q(0)*q(1)+6*q(0)*q(1)*q(2)+2*q(0)*q(2)+2*q(1)*q(2)-q(0)-q(1)-q(2)
hamiltonianBQ_new143 = 2*q(0)*q(1)*q(2)*q(3) + 2*q(0)*q(2) - q(0)*q(3) - q(0) - q(1)*q(2) + 2*q(1)*q(3) - q(1) - q(2) - q(3)
hamiltonianBQ_35 = q(0)-q(0)*q(1)

if Holder != 0:
    step = 4
    result = vqe.Vqe(vqe.QaoaAnsatz(hamiltonianFromString, step)).run() 
    resultCleanUp(result, number, SymbolDict)
else: 
    print("solved without using quantum")
