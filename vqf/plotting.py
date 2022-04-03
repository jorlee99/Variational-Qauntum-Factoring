import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
import csv
import time
from preprocessing import *




def plot_probs(probs):
    """Produces a bar plot of measurement outcome probabilities
    labelled by bitstrings.

    
    Args:
        probs (array[float]): An array of measurement outcome probabilities.
    """
    # n_qubits = int(np.log2(len(probs)))
    # fig, ax = plt.subplots(figsize=(8, 8))
    # ax.bar(range(len(probs)), probs[1])
    # ax.set_xticks(range(len(probs)))
    # ax.set_xticklabels(
    #     [str(np.binary_repr(x, n_qubits)) for x in range(len(probs))], 
    #     rotation=90
    # )


def plot_qubits():
    # get all possible prime values under a threshold
    def get_primes(n):
        primes = []
        for i in range(2, n):
            isPrime = True
            for num in range(2, int(i ** 0.5) + 1):
                if i % num == 0:
                    isPrime = False
                    break

            if isPrime:
                primes.append(i)
        return primes

    def get_qubits_from_clauses(clauses):
        variable_holder = []
        for clause in clauses:
            for symbol in clause.free_symbols:
                if symbol not in variable_holder:
                    variable_holder.append(symbol)
        n_qubits = len(variable_holder)
        return n_qubits

    threshold = 1000#1e5
    primes = get_primes(int(np.sqrt(threshold)))
    primes = primes[1:]

    n_qubits_no_preprocessing = []
    n_qubits_with_preprocessing = []
    m_used= []

    # file_name = "preprocessing_vs_no_results.csv"
    plot_name = "preprocessing_vs_no_plot.png"
    print(primes)
    for p in primes:
        for q in primes:
            # edge cases
            if p < q :
                continue

            m = p*q

            # edge cases
            if m > threshold:
                continue

            m_used.append(m)
            test_number = Preprocessing(m, len(bin(p)[1:]), len(bin(q)[1:]))
            test_number.create_clauses()

            #print(f"{m}: {test_number.clauses}")
            n_qubits_no_preprocessing.append(get_qubits_from_clauses(test_number.clauses))
            
            # apply preprocessing
            test_number.simplify_clauses()
            n_qubits_with_preprocessing.append(get_qubits_from_clauses(test_number.clauses))
            
    # print(n_qubits_no_preprocessing)
    # print(n_qubits_with_preprocessing)

    fig = plt.figure()
    ax = fig.add_subplot(1, 1, 1)

    ax.scatter(m_used, n_qubits_no_preprocessing, label="No classical preprocessing", s=10)
    ax.scatter(m_used, n_qubits_with_preprocessing, label="Classical preprocessing", s=10)
    ax.set_xlabel("Biprime to be factored")
    ax.set_ylabel("Number of qubit required")
    ax.set_xscale('log')
    plt.legend()
    plt.savefig(plot_name)
    plt.show()
            # x, z = assess_number_of_unknowns(p_dict, q_dict, z_dict)
            # qubits_required_with_preprocessing.append([m, x, z])


plot_qubits()