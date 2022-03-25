import pennylane as qml
from sympy import Symbol, Sum, sympify, Add, Mul, Pow, Number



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
    for clause in clauses:
        if clause != 0:
            for variable in list(clause.free_symbols):
                symbolValue = str(variable)
                if (symbolValue not in VariableHashMap.keys()):
                    VariableHashMap[symbolValue] = wireCount
                    wireCount+=1
    return VariableHashMap, wireCount

#possible Cost hamiltonian?
def createFactoringHam (clauses,VariableHashMap):
    #Factoring hamiltonian H = 1/2*(1-PauliZ)
    observables = []
    coeffs = []
    for clause in clauses:
        if (clause.func == Add):
            elements = clause.args
        elif (clause.func == Mul):
            elements = clause
        for sigma in elements:
            #if just a constant 
            if sigma.free_symbols == 0 and sigma.args[0] == Number:
                observables.append(qml.Identity(0))
                coeffs.append(int(sigma.args[0]))
            elif (len(sigma.free_symbols)==1):
                if (sigma.func == Mul):
                    coeffs.append(((0.5)*int(sigma.args[0]))) #1 coefficient
                    coeffs.append(((-0.5)*int(sigma.args[0]))) #Z coefficient
                else:
                    coeffs.append(0.5) #1 coefficient
                    coeffs.append(-0.5) #Z coefficient
                symbol = sigma.free_symbols
                wire = VariableHashMap[symbol]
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
                symbol = sigma.free_symbols
                wire1 = VariableHashMap[symbol[0]]
                wire2 = VariableHashMap[symbol[1]]
                observables.append(qml.Identity(wire1))
                observables.append(qml.PauliZ(wire1))
                coeffs.append(0.5)
                coeffs.append(-0.5)
                observables.append(qml.Identity(wire2))
                observables.append(qml.PauliZ(wire2))
    observable_grouping, coeff_grouping = qml.grouping.group_observables(observables,coeffs,'anticommuting','lf')
    costHamiltonian = [coeff_grouping,observable_grouping]
    return costHamiltonian




def createGraph ():
    return

def createHamUsingGraph (): #get cost and mixer hamiltonian
    return

def getAnsatz ():
    return





# def createGroundStateEncoding (VariableHashMap):

clauses_35 = [
    - Symbol("q_1") * Symbol("q_2") + Symbol("q_1")
]

clauses_143 = [
    Symbol("p_1") + Symbol("q_1") - 1,
    Symbol("p_2") + Symbol("q_2") - 1,
    Symbol("p_2") * Symbol("q_1") + Symbol("p_1") * Symbol("p_2") - 1
]

clauses_175 = [
    Symbol("p_1") + Symbol("q_1") + Symbol("r_1") - 1,
    Symbol("p_1") * Symbol("q_1") + Symbol("q_q") * Symbol("r_1") + Symbol("p_1") * Symbol("r_1")
]

print(createCostHam(clauses_143))

# test_clause_equation1 = Symbol("q_4")*Symbol("p_2") + Symbol("q_3")  - 1
# test_clause_equation2 = Symbol("q_4")*Symbol("p_2") + Symbol("q_3")  - 1
# test_equations = [test_clause_equation1,test_clause_equation2]
#print(createCostHam(test_equations))
