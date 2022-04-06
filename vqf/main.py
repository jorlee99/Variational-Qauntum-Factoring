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

clauses_56153 = [
    Symbol("p_3")+Symbol("q_3")-1,
    Symbol("p_4")+Symbol("q_4")-1,
    Symbol("p_4")* Symbol("q_3") + Symbol("p_3")* Symbol("q_4") -1,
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

number = Preprocessing(m, n_p, n_q)
number.apply_preprocessing()

Holder = getHamiltonianCoeffs(number.clauses)


# expo = e.exp
# print("Coeff = ",coeff,"\r\n")
# print("Exp = ",expo,"\r\n")

# print("HI")
# symbols = {symbol: Symbol(f"q({i})") for i, symbol in enumerate(Holder.free_symbols)}
# print(symbols)
# Holder = Holder.subs(symbols)
# print(Holder)
# print("BYE")
# print(str(Holder))



# SymbolDict = {}
# for i in range(len(list(Holder.free_symbols))):
#     for symbol 
#     SymbolDict[i] = (list(Holder.free_symbols)[i])
#     Holder = Holder.subs(list(Holder.free_symbols)[i],Symbol('q('+str(SymbolDict.get(list(Holder.free_symbols)[i]))+')'))
# print(f"\n{Holder}")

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
# print(hamiltonianFromString)


hamiltonianBQ_143 = -3*q(0)-q(1)-q(2)+2*q(0)*q(2)-3*q(1)*q(2)+2*q(0)*q(1)*q(2)-3*q(3)+q(0)*q(3)+2*q(1)*q(3)+2*q(1)*q(2)*q(3)
hamiltonianBQ_175 = 2*q(0)*q(1)+6*q(0)*q(1)*q(2)+2*q(0)*q(2)+2*q(1)*q(2)-q(0)-q(1)-q(2)
hamiltonianBQ_new143 = 2*q(0)*q(1)*q(2)*q(3) + 2*q(0)*q(2) - q(0)*q(3) - q(0) - q(1)*q(2) + 2*q(1)*q(3) - q(1) - q(2) - q(3)
                        # 2*p_1*p_2*q_1*q_2 + 2*p_1*q_1 - p_1*q_2 - p_1 - p_2*q_1 + 2*p_2*q_2 - p_2 - q_1 - q_2 + 1
hamiltonianBQ_35 = q(0)-q(0)*q(1)
# 1011
# 
# q2 q1 1

# {0: 1, 1: 1 - q_1, 2: q_2, 3: 0, 4: 0, 5: 1 - q_2}
# Updated q: 
# {0: 1, 1: q_1, 2: q_2}
# Updated z: 
# {(2, 3): q_2, (3, 4): q_2, (3, 5): 0, (4, 5): q_2}

# {0: 1, 1: 1 - q_1, 2: 1 - q_2, 3: p_3, 4: p_4, 5: p_5, 6: p_6, 7: p_7}
# Updated q: 
# {0: 1, 1: q_1, 2: q_2, 3: q_3}


# p_7 p_6 p_5 p_4 p_3 1-q_2 1-q_1 1
# q_3 q_2 q_1 1
# {(2, 3): 0, (3, 4): z_3_4, (3, 5): 0, (4, 5): z_4_5, (4, 6): z_4_6, (5, 6): z_5_6, (5, 7): z_5_7, (6, 7): z_6_7}

# p_0 = 1
# p_1 = 1 - q_1
# p_2 = 1 - q_2
# p_3 = p_3
# p_4 = p_4
# p_5 = p_5
# p_6 = p_6
# p_7 = p_7
# q_0 = 1
# q_1 = q_1
# q_2 = q_2
# q_3 = q_3
# z_2_3 = 0
# z_3_4 = z_3_4
# z_3_5 = 0
# z_4_5 = z_4_5
# z_4_6 = z_4_6
# z_5_6 = z_5_6
# z_5_7 = z_5_7
# z_6_7 = z_6_7

# p_3 - 2*q_1*q_2 + q_1 + q_2 + q_3 - 2*z_3_4 - 1
# p_3*q_1 + p_4 - q_1*q_3 + q_3 + z_3_4 - 2*z_4_5 - 4*z_4_6
# p_3*q_2 + p_4*q_1 + p_5 - q_2*q_3 + q_3 + z_4_5 - 2*z_5_6 - 4*z_5_7
# p_3*q_3 + p_4*q_2 + p_5*q_1 + p_6 + z_4_6 + z_5_6 - 2*z_6_7
# p_4*q_3 + p_5*q_2 + p_6*q_1 + p_7 + z_5_7 + z_6_7 - 1
# p_5*q_3 + p_6*q_2 + p_7*q_1
# p_6*q_3 + p_7*q_2
# p_7*q_3

# p_3 - 2*q_1*q_2 + q_1 + q_2 + q_3 - 2*z_3_4 - 1
# p_3*q_1 + p_4 - q_1*q_3 + q_3 + z_3_4 - 2*z_4_5 - 4*z_4_6
# p_3*q_2 + p_4*q_1 + p_5 - q_2*q_3 + q_3 + z_4_5 - 2*z_5_6 - 4*z_5_7
# p_3*q_3 + p_4*q_2 + p_5*q_1 + p_6 + z_4_6 + z_5_6 - 2*z_6_7
# p_4*q_3 + p_5*q_2 + p_6*q_1 + p_7 + z_5_7 + z_6_7 - 1
# p_5*q_3 + p_6*q_2 + p_7*q_1
# p_6*q_3 + p_7*q_2
# p_7*q_3

#35

# 1-q2 0 0 q2 1-q1 1
# q2 q1 1
# 0 0 0 1 0 1
# 1 1 1
# p1 = 1
# p2 = 0
# q1 = 0
# q2 = 1
# 1 p1 p2 1
# 1 q1 q2 1
# 1 1 0 1
# 1 0 1 1
# print(hamiltonianBQ_35)
if Holder != 0:
    step = 4
    result = vqe.Vqe(vqe.QaoaAnsatz(hamiltonianFromString, step)).run() 
    print(result.most_common(5)) 
    print(SymbolDict)
    print(SymbolDict)

    possibleValueDict = {}
    probValueDict = {}
    for i in range(len(result.most_common(5))):
        j = 0
        for symbol in SymbolDict:
            holder = result.most_common(5)[i][0]
            possibleValueDict[symbol] = holder[j]
            j+=1
        for term in number.known_terms:
            if(number.known_terms[term] == 1 or number.known_terms[term] == 0):
                for k in range(number.n_p):
                    if ((str(term) == ("p_"+str(k))) and (str(term) not in SymbolDict)):
                        possibleValueDict[str(term)] = number.known_terms[term]
                for k in range(number.n_q):
                    if ((str(term) == ("q_"+str(k))) and (str(term) not in SymbolDict)):
                        possibleValueDict[str(term)] = number.known_terms[term]
        probValueDict[str(possibleValueDict)] = result.most_common(5)[i][1]
    print(probValueDict)

    p_array = [0]*number.n_p
    q_array = [0]*number.n_q
    if(number.knownFlag):
            p_array[-1] = 1
            q_array[-1] = 1
    p_array[0] = 1
    q_array[0] = 1
    possibleP = []
    possibleQ = []
    for i in probValueDict:
        print(i)
        for j in range(len(str(i))):
            if 'p' == str(i)[j]:
                p_array[int(str(i)[j+2])] = int(str(i)[j+6])
            if 'q' == str(i)[j]:
                q_array[int(str(i)[j+2])] = int(str(i)[j+6])
        possibleP.append(p_array)
        possibleQ.append(q_array)
        p_array = [0]*number.n_p
        q_array = [0]*number.n_q
        if(number.knownFlag):
            p_array[-1] = 1
            q_array[-1] = 1
        p_array[0] = 1
        q_array[0] = 1
    print(possibleP)
    print(possibleQ)

    pVal = 0
    qVal = 0
    pValArr = []
    qValArr = []
    mArr = []
    for i in range(len(possibleP)):
        for index,Bit in enumerate(possibleP[i]):
            pVal += Bit*(2**(index))
        pValArr.append(pVal)
        pVal = 0
    for i in range(len(possibleQ)):
        for index,Bit in enumerate(possibleQ[i]):
            qVal += Bit*(2**(index))
        qValArr.append(qVal)
        qVal = 0
    for i in range(len(pValArr)):
        mArr.append(pValArr[i]*qValArr[i])
    print(mArr)
    for i in range(len(mArr)):
        # print(number.m_val)
        if (mArr[i] == number.m_val and (pValArr[i]!=35 or qValArr[i]!=35)):
            print("p = ",pValArr[i],"q = ", qValArr[i])
else: 
    print("solved without using quantum")
#for i in probValueDict
    #i[0]

# map, wires = quantizeMap(clauses_175)
# print("Map",map)

# H = 0
# #x = Symbol('x', real=True)
# for clause in clauses_175:
#     H += clause**2
# print(f"Presimplified H: {H}")

# H = simplify(expand(H))
# print(H)
# coeffs,obs = createFactoringHam(H,map)
# print(f"Coefficients: {coeffs}")
# print(f"Observables: {obs}")
# mat = np.zeros((16,16))
# for coeff, ob in zip(coeffs, obs):
#     mat += coeff*qml.grouping.pauli_word_to_matrix(pauli_word=ob, wire_map={0:0, 1:1, 2:2, 3:3})
# print("Mat is\r\n",mat)

# # FOR COMPARING WITH CORRECT H MATRIX
# mat_correct = np.diag([5,2,4,1,4,3,0,1,2,0,3,1,1,1,1,3])
# coeffs, obs_list = qml.utils.decompose_hamiltonian(mat_correct)
# print(qml.Hamiltonian(coeffs, obs_list))

# coeffs_test = [1,-0.5,0.5,-0.5]
# obs_test = [qml.Identity(0),qml.PauliZ(0),qml.Identity(2),qml.PauliZ(2)]
# Hamiltonian = qml.Hamiltonian(coeffs_test,obs_test)
# Hamiltonian = qml.Hamiltonian(coeffs,obs)
# print(f"Hamiltonian: {Hamiltonian}")
# Mixer = createAdmixerHam(wires)
# print(gradientOptimizer([np.random.normal(size = wires),np.random.normal(size = wires)],Hamiltonian,Mixer,wires))
