# from scipy.optimize import minimize
# # import torch
# import pennylane as qml
# import matplotlib.pyplot as plt
# import networkx as nx

# # #bfgs optimizer using pytorch
# # def torchBFGSOptimizer ():
# #     optimizer = torch.optim.LBFGS()
# #     return optimizer

# #https://pennylane.readthedocs.io/en/stable/introduction/interfaces/numpy.html
# #SEE IF ANSATZ DOES WHAT U WANT IT TO DO
# #BECAUSE NO GUARANTEE ANSATZ IS PASSED PROPERLY
# # def numpyBFGSOptimizer (angle_array, costHam, wires):
# #     dev = qml.device("qulacs.simulator", wires=wires)
# #     @qml.qnode(dev) 
# #     def cost():
# #         ansatz(angle_array)
# #         return qml.expval(costHam)
# #     optimizer = minimize(cost, angle_array, method='BFGS')
# #     return optimizer

# def gradientOptimizer (angle_array, costHam, mixerHam, wires):
#     print(angle_array)
#     dev = qml.device("default.qubit", wires = wires)

#     def qaoa_layer(gamma, beta):
#         qml.qaoa.cost_layer(gamma, costHam)
#         qml.qaoa.mixer_layer(beta, mixerHam)
#         return

#     @qml.qnode(dev)
#     def cost(angle_array0,angle_array1):
#         for w in range(wires):
#             print(w)
#             qml.Hadamard(wires=w)
#         print(angle_array0)
#         qml.layer(qaoa_layer, len(angle_array0), angle_array0, angle_array1)
#         print("layers done")
#         return qml.expval(costHam)
    
#     @qml.qnode(dev)
#     def probs(angle_array0,angle_array1):
#         for w in range(wires):
#             qml.Hadamard(wires=w)
#         qml.layer(qaoa_layer, len(angle_array[0]), angle_array0, angle_array1)
#         return qml.probs(wires=range(wires))
    
#     print("Starting optimizer")
#     optimizer = qml.GradientDescentOptimizer(stepsize = 0.01)
#     print("Iterating optimizer")
#     for i in range(100):
#         angle_array[0],angle_array[1] = optimizer.step(cost,angle_array[0],angle_array[1])
#     # probs = probs(angle_array)
#     # plot_probs(probs)
#     # plt.show()
#     return angle_array


# def plot_probs(probs):
#         """Produces a bar plot of measurement outcome probabilities
#         labelled by bitstrings.
        
#         Args:
#             probs (array[float]): An array of measurement outcome probabilities.
#         """
#         n_qubits = int(np.log2(len(probs)))
#         fig, ax = plt.subplots(figsize=(8, 8))
#         ax.bar(range(len(probs)), probs)
#         ax.set_xticks(range(len(probs)))
#         ax.set_xticklabels(
#             [str(np.binary_repr(x, n_qubits)) for x in range(len(probs))], 
#             rotation=90
#         )
