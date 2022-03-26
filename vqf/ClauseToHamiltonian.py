import pennylane as qml
from preprocessing import *
from sympy import Symbol, Sum, simplify, Add, Mul, Pow, Number, expand



#mixer hamiltonian
def createAdmixerHam (wires):
    H_x = qml.qaoa.mixers.x_mixer(wires)
    return H_x

#classical energy function
def createEnergy (clauses):
    EnergyState = 0
    for i in range(len(clauses)):
        EnergyState += clauses[i]**2

    return EnergyState

#create hashmap of symbols and wires
def quantizeMap (clauses):
    VariableHashMap = {}
    wireCount = 0
    # H = 0
    # #x = Symbol('x', real=True)
    # for clause in clauses:
    #     H += clause**2

    # H = expand(H)
    # terms = H.args
    # H_clean = 0
    # for i, term in enumerate(terms):
    #     print(f"Term {i}: {term}")
    #     new_term = term
    #     if term.func == Pow:
    #         new_term = term.args[0]
    #         print(new_term)

    #     elif term.func == Mul:
    #         variables = term.args
    #         mul_term = 1
    #         for variable in variables:
    #             if variable.func == Pow:
    #                 mul_term *= variable.args[0]
    #                 print(mul_term)
        
    #     H_clean += new_term


    # print(f"CLEANED: {H_clean}")
    # H = simplify(H_clean)

    # for clause in clauses:
    #     if clause != 0:
    #         for variable in list(clause.free_symbols):
    #             symbolValue = str(variable)
    #             if (symbolValue not in VariableHashMap.keys()):
    #                 VariableHashMap[symbolValue] = wireCount
    #                 wireCount+=1
    for clause in clauses:
        if clause != 0:
            H = 0
            #x = Symbol('x', real=True)
            for clause in clauses:
                H += clause**2

            H = expand(H)
            for variable in list(H.free_symbols):
                symbolValue = str(variable)
                if (symbolValue not in VariableHashMap.keys()):
                    VariableHashMap[symbolValue] = wireCount
                    wireCount += 1
    return VariableHashMap, wireCount

#possible Cost hamiltonian?
def createFactoringHam (clauses,VariableHashMap):
    #Factoring hamiltonian H = 1/2*(1-PauliZ)
    observables = []
    coeffs = []
    for clause in clauses:
        if(clause == 0):
            pass
        else:
            if (clause.func == Add):
                elements = clause.args
            elif (clause.func == Mul):
                elements = clause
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
                    print("ERROR: Higher than quadratic terms are not possible")
                    pass
    return coeffs,observables

# def createGroundStateEncoding (VariableHashMap):

# test_clause_equation1 = Symbol("q_4")*Symbol("p_2") + Symbol("q_3")  - 1
# test_clause_equation2 = Symbol("q_4")*Symbol("p_2") + Symbol("q_3")  - 1
# test_equations = [test_clause_equation1,test_clause_equation2]
#print(createCostHam(test_equations))
