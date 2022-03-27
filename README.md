# CPEN-400Q-Final-Project
Implementation of "Variational Quantum Factoring"

## Research Paper 
https://arxiv.org/pdf/1808.08927.pdf

## Algorithm Overview
1. Preprocessing to find number of qubits needed
    1. create clauses 
    2. simplify clause (by applying classical preprocessing rules)
    3. construct the Ising Hamiltonian to optimize
2. Apply VQF algorithm
    1. use QAOA to minimize cost function
    2. apply BFGS optimization to converge to solution

## Group members:
Andrew Haselhan, Jacky Yu, Jordan Lee, Karmen Wang

## Helpful Resources
https://arxiv.org/pdf/1411.6758.pdf <br />
https://quantumcomputing.stackexchange.com/questions/11663/how-to-convert-qubo-problem-to-ising-hamiltonian <br />
https://quantumcomputing.stackexchange.com/questions/14098/qubo-ising-hamiltonians-and-vqa/14114#14114 <br />
https://github.com/Blueqat/Blueqat <br />


