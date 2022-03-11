import pennylane as qml
from sympy import Symbol, Sum, sympify, Add, Mul, Pow, Number
from scipy.optimize import minimize
import torch

#mixer hamiltonian
def createAdmixerHam (wires):
    H_x = qml.qaoa.mixers.x_mixers(wires)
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
    observables = []
    coeffs = []
    for clause in clauses:
        if (clause.func == Add):
            elements = clause.args
        elif (clause.func == Mul):
            elements = clause
        for sigma in elements:
            if sigma.free_symbols == 0:
                observables.append(qml.Identity(0))
                coeffs.append(int(sigma))
            elif (len(sigma.free_symbols)==1):
                if (sigma.func == Mul):
                    coeffs.append(((0.5)*int(sigma.args[0])))
                    coeffs.append(((-0.5)*int(sigma.args[0])))
                else:
                    coeffs.append(0.5)
                    coeffs.append(-0.5)
                symbol = sigma.free_symbols
                wire = VariableHashMap[symbol]
                observables.append(qml.Identity(wire))
                observables.append(qml.PauliZ(wire))
    #create it for 2 terms

def createGraph ():
    return

def createHamUsingGraph (): #get cost and mixer hamiltonian
    return

def getAnsatz ():
    return

#bfgs optimizer using pytorch
def torchBFGSOptimizer ():
    optimizer = torch.optim.LBFGS()
    return optimizer

#https://pennylane.readthedocs.io/en/stable/introduction/interfaces/numpy.html
#SEE IF ANSATZ DOES WHAT U WANT IT TO DO
#BECAUSE NO GUARANTEE ANSATZ IS PASSED PROPERLY
def numpyBFGSOptimizer (angles, costHam, wires):
    ansatz = ansatzSetUp(wires,angles)
    dev = qml.device("qulacs.simulator", wires=wires)
    @qml.qnode(dev) 
    def cost():
        ansatz(angles)
        return qml.expval(costHam)
    optimizer = minimize(cost, angles, method='BFGS')
    return optimizer
    
                    
def qaoa_layer(gamma, beta, costHam, mixerHam):
    qml.qaoa.cost_layer(gamma, costHam)
    qml.qaoa.mixer_layer(beta, mixerHam)
    return

def ansatzSetUp (wires,depth):
    
    def qaoaAnsatz (angles, **kwargs):
        for w in wires:
            qml.Hadamard(wires=w)
        qml.layer(qaoa_layer, depth, angles[0], angles[1])
    return qaoaAnsatz






# def createGroundStateEncoding (VariableHashMap):

            

# test_clause_equation1 = Symbol("q_4")*Symbol("p_2") + Symbol("q_3")  - 1
# test_clause_equation2 = Symbol("q_4")*Symbol("p_2") + Symbol("q_3")  - 1
# test_equations = [test_clause_equation1,test_clause_equation2]
# print(createCostHam(test_equations))
