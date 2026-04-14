import pennylane as qml
from preprocessing import *
from sympy import Symbol, Sum, simplify, Add, Mul, Pow, Number, expand, Poly



# mixer hamiltonian (unused source code)
def createAdmixerHam (wires):
    H_x = qml.qaoa.mixers.x_mixer(wires)
    return H_x

# classical energy function (unused source code)
def createEnergy (clauses):
    EnergyState = 0
    for i in range(len(clauses)):
        EnergyState += clauses[i]**2
    print(EnergyState)
    return EnergyState

# create hashmap of symbols and wires (unused source code)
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


def get_qubo_coeffs(clauses):
    '''
    Applies sympy operations for H = sum(Ci^2), eq. 7 in paper, and expands then simplifies the expression 

    Args: 
        clauses (array[sympy expression]): list of clauses with each variable being a symbol
    
    Returns:
        H (sympy expression): Factoring Hamiltonian sympy expression of simplified and expanded clauses^2
    '''
    H = 0
    
    # process to square clause and add to H expression
    # ex. clauses = [1+p_1, 1+q_1] -> H = (1+p_1)^2 + (1+q_1)^2
    for clause in clauses:
        H += clause**2

    # expand our H expression 
    H = expand(H)
    
    # sub-routine to clean up/ simplify expanded expression
    # simplification done: x^2 -> x (since it is binary)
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

    # combine like terms 
    H = simplify(H_clean)
    # print(f"SIMPLIFIED: {H}")
    return H

def resultCleanUp(result, number, SymbolDict):
    '''
    Function to print out final p and q results 

    Args:
        result (Dict(string: float)): results with the probabilities from QAOA 
        number (preprocessing object): preprocessing object to be able to access the attributes
        SymbolDict(Dict(string:float)): dictionary of the unknown bit variables
    
    Return:
        None
    '''
    possibleValueDict = {}
    probValueDict = {}

    # sub-routine to assign top 5 highest probabilities to our known bit values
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
                p_array[int(str(i)[j+2])] = int(str(i)[j+6]) # for offsetting string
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
    print(f"possible P: {possibleP}")
    print(f"possible Q: {possibleQ}")


    # sub-routine to get an convert from p, q dictionary of bit vals to integer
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

