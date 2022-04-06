import matplotlib.pyplot as plt
import numpy as np
from preprocessing import *




def plot_probs():
    """Produces a bar plot of measurement outcome probabilities
    labelled by bitstrings.

    
    Args:
        probs (array[float]): An array of measurement outcome probabilities.
    """

    number = [25,35,55]
    highProb = [49.99999999999996,49.999999999999986,49.99999999999997]
    lowProb = [1.3505711204186077,24.24764991331849,2.091779972030151]
    qubits = [9,5,9]
    qubitsAfter = [2,2,2]
    fig = plt.figure()
    x = np.arange(len(number))  # the label locations
    width = 0.2  # the width of the bars
    ax = fig.add_subplot(1, 1, 1)
    rects1 = ax.bar(x + 2*width/4,highProb,width,label = "Probability knowing size")
    rects2 = ax.bar(x - 2*width/4,lowProb,width,label = "Probability without size")
    rects3 = ax.bar(x - 6*width/4,qubits,width,label = "Number of qubits when not knowing size")
    rects4 = ax.bar(x + 6*width/4,qubitsAfter,width,label = "Number of qubits when knowing size")
    ax.bar_label(rects1, padding=3)
    ax.bar_label(rects2, padding=3)
    ax.bar_label(rects3, padding=3)
    ax.bar_label(rects4, padding=3)
    ax.set_xticks(x, number)
    plt.legend()
    plt.show()


def plot_qubits(threshold=1e4):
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

    primes = get_primes(int(np.sqrt(threshold)))
    primes = primes[1:]

    n_qubits_no_preprocessing = []
    n_qubits_with_preprocessing = []
    m_used= []

    file_name = "preprocessing_vs_no_results.csv"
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
plot_probs()