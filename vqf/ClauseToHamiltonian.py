import pennylane as qml
from preprocessing import *
from sympy import Symbol, Sum, simplify, Add, Mul, Pow, Number, expand, Poly



#mixer hamiltonian
def createAdmixerHam (wires):
    H_x = qml.qaoa.mixers.x_mixer(wires)
    return H_x

#classical energy function
def createEnergy (clauses):
    EnergyState = 0
    for i in range(len(clauses)):
        EnergyState += clauses[i]**2
    print(EnergyState)
    return EnergyState

#create hashmap of symbols and wires
def quantizeMap (clauses):
    VariableHashMap = {}
    wireCount = 0
    for clause in clauses:
        if clause != 0:
            for variable in list(clause.free_symbols):
                symbolValue = str(variable)
                if (symbolValue not in VariableHashMap.keys()):
                    VariableHashMap[symbolValue] = wireCount
                    wireCount+=1

    return VariableHashMap, wireCount

#possible Cost hamiltonian?
def createFactoringHam (clause,VariableHashMap):
    #Factoring hamiltonian H = 1/2*(1-PauliZ)
    observables = []
    coeffs = []
    elements = []
    if (clause.func == Add):
        elements = clause.args
    elif (clause.func == Mul):
        elements = clause
    print(clause.func)
    for sigma in elements:
        #if just a constant 
        if sigma.free_symbols == 0 and sigma.args[0] == Number:
            observables.append(qml.Identity(0))
            coeffs.append(int(sigma.args[0]))
        elif (len(list(sigma.free_symbols))==1):
            if (sigma.func == Mul):
                coeffs.append(((0.5)*int(sigma.args[0]))) #1 coefficient
                coeffs.append(((-0.5)*int(sigma.args[0]))) #Z coefficient
            else:
                coeffs.append(0.5) #1 coefficient
                coeffs.append(-0.5) #Z coefficient
            symbol = list(sigma.free_symbols)
            wire = VariableHashMap[str(symbol[0])]
            observables.append(qml.Identity(wire))
            observables.append(qml.PauliZ(wire))
        #create it for 2 terms
        elif(len(sigma.free_symbols) == 2 and sigma.func == Mul):
            if(sigma.args[0] == Number):
                coeffs.append((0.5)*int(sigma.args[0])) 
                coeffs.append(-(0.5)*int(sigma.args[0]))
            else:
                coeffs.append(0.5) #1 coefficient
                coeffs.append(-0.5) #Z coefficient
            symbol = list(sigma.free_symbols)
            wire1 = VariableHashMap[str(symbol[0])]
            wire2 = VariableHashMap[str(symbol[1])]
            observables.append(qml.Identity(wire1))
            observables.append(qml.PauliZ(wire1))
            coeffs.append(0.5)
            coeffs.append(-0.5)
            observables.append(qml.Identity(wire2))
            observables.append(qml.PauliZ(wire2))
        else:
            print(sigma)
            print("ERROR: Higher than quadratic terms are not possible")
            pass
    return coeffs, observables

def getHamiltonianCoeffs(clauses):
    H = 0
    #x = Symbol('x', real=True)
    for clause in clauses:
        H += clause**2

    H = expand(H)
    #print(H)
    terms = H.args
    H_clean = 0
    for i, term in enumerate(terms):
        #print(f"Term {i}: {term}")
        new_term = term
        if term.func == Pow:
            new_term = term.args[0]
            #print(new_term)
        
        else:
            #print(term.args)
            mul_term = 1
            for i in term.args:
                #print(i.func)
                holder_coeff = 1
                holder_term= 1
                if i.func == Pow:
                    for j in range(len(list(i.free_symbols))):
                        holder_term = list(i.free_symbols)[j]
                        #print(i.args)
                        #print(f"Term with power: {holder_term}")
                        # case for single degree polynomials
                        if isinstance(i, Number):
                            holder_coeff = i
                            #print(f"Coeff {i}")
                        mul_term *= holder_coeff*holder_term
                else:
                    holder_term = i
                    mul_term *= holder_coeff*holder_term
                
            new_term = mul_term
            #print(f"cleaned term: {mul_term}")
        
        H_clean += new_term

    #print(f"CLEANED: {H_clean}\n")
    H = simplify(H_clean)
    # print(f"SIMPLIFIED: {H}")
    return H

def teehee(clauses):
    def tr1(clause):
        # Simplify
        known_terms = {}
        if clause.func == Pow and clause.args[0].func == Symbol:
            known_terms[clause] = clause.args[0]

        # Repeat for subterms
        for term in clause.args:
            known_terms.update(tr1(term))

        return known_terms

    H = 0
    #x = Symbol('x', real=True)
    for clause in clauses:
        H += clause**2

    H = expand(H)
    known_terms = tr1(H)
    H = H.subs(known_terms).expand()
    print(H)
    return H

def resultCleanUp(result, number, SymbolDict):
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
        if (mArr[i] == number.m_val and (pValArr[i]!=number.m_val and qValArr[i]!=number.m_val)):
            print("p = ",pValArr[i],"q = ", qValArr[i], "prob = ", result.most_common(5)[i][1]*100, "%")


# def createGroundStateEncoding (VariableHashMap):

# test_clause_equation1 = Symbol("q_4")*Symbol("p_2") + Symbol("q_3")  - 1
# test_clause_equation2 = Symbol("q_4")*Symbol("p_2") + Symbol("q_3")  - 1
# test_equations = [test_clause_equation1,test_clause_equation2]
#print(createCostHam(test_equations))
