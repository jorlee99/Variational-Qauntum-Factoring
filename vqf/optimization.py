from scipy.optimize import minimize
import torch
import pennylane as qml

def find_optimal_QAOA_Angles():
    beta = 0
    gamma = 0



    return beta, gamma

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
