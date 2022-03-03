# CPEN-400Q-Final-Project
Implementation of "Variational Quantum Factoring"

## Research Paper 
https://arxiv.org/pdf/1808.08927.pdf

## Algorithm Overview
1. Preprocessing to find number of qubits needed
    a. create clauses 
    b. simplify clause (by applying classical preprocessing rules)
    c. construct the Ising Hamiltonian to optimize
2. Apply VQF algorithm
    a. use QAOA to minimize cost function
    b. apply BFGS optimization to converge to solution

## Group members:
Andrew Haselhan, Jacky Yu, Jordan Lee, Karmen Wang

