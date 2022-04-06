from biprimes_lists import *
import numpy as np
import sympy as sp
from sympy import *
from preprocessing import *
from ClauseToHamiltonian import *
import pennylane as qml
from blueqat import vqe 
from blueqat.pauli import qubo_bit as q 
import collections

'''
This is a script to test the factoring the list of m's in biprimes_lists.py

For results please look at the file test_factoring_results.txt in the CPEN-400Q-Final-Project directory

Summary of results:
    - 81/95 test cases were attempted successfully, the remaining tests were too large to factor
    - Passed 54/81 of the tests factored correctly, we noticed that test cases failed due to 
        requiring too many qubits

Command to run script:
    python3 -m test_factoring.py
'''

for test, parameters in test_factors.items():
    m, n_p, n_q = parameters
    
    number = Preprocessing(m, n_p, n_q)
    number.apply_preprocessing()

    Holder = getHamiltonianCoeffs(number.clauses)

    SymbolDict = {}
    index = 0
    for variable in list(Holder.free_symbols):
        symbolValue = str(variable)
        if (symbolValue not in SymbolDict.keys()):
            SymbolDict[symbolValue] = index
            index+=1
    #print(SymbolDict)
    for variable in list(Holder.free_symbols):
        Holder = Holder.subs(variable, str('q('+str(SymbolDict.get(str(variable)))+')'))
    #print("Holder val is ",Holder)
    string_holder = str(Holder)

    hamiltonianFromString = eval(string_holder)

    if Holder != 0:
        step = 4
        result = vqe.Vqe(vqe.QaoaAnsatz(hamiltonianFromString, step)).run() 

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
        # print(probValueDict)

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

        for i in range(len(mArr)):
            if (mArr[i] == number.m_val and (pValArr[i]!=number.m_val or qValArr[i]!=number.m_val)):
                print(f"m = {number.m_val}, p = {pValArr[i]}, q = {qValArr[i]}, qubits = {len(SymbolDict)}, CORRECT")
                break

            elif (i == len(mArr)-1):
                print(f"m = {number.m_val}, p = {pValArr[i]}, q = {qValArr[i]}, qubits = {len(SymbolDict)}, INCORRECT")
    
    else:
        print(f"m = {number.m_val}, No quantum needed")