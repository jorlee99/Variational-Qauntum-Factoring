from sympy import *
from preprocessing import *
from ClauseToHamiltonian import *
from biprimes_lists import *
from plotting import *
from blueqat import vqe 
from blueqat.pauli import qubo_bit as q 

#Setup some clauses 55, 3, 4
number = Preprocessing(55)
# create clauses print them out
number.create_clauses()
for i in range(len(number.clauses)):
    print(number.clauses[i])
print()

# simplify clauses and print them out
number.simplify_clauses()
for i in range(len(number.clauses)):
    print(number.clauses[i])
print()

#get hamiltonian pauli terms
Holder = getHamiltonianCoeffs(number.clauses)

#create a dictionary with an index
SymbolDict = {}
index = 0

#populate dictioanry with key = symbolvalue and value = index
for variable in list(Holder.free_symbols):
    symbolValue = str(variable)
    if (symbolValue not in SymbolDict.keys()):
        SymbolDict[symbolValue] = index
        index+=1
print(SymbolDict)

#change it into qubo form
for variable in list(Holder.free_symbols):
    Holder = Holder.subs(variable, str('q('+str(SymbolDict.get(str(variable)))+')'))
print(Holder)

#convert it to a string and evaluate it
string_Holder = str(Holder)
costHamiltonian = eval(string_Holder)
print(costHamiltonian)

#Run the qaoa
if Holder != 0:
    step = 4
    result = vqe.Vqe(vqe.QaoaAnsatz(costHamiltonian, step)).run() 
    resultCleanUp(result, number, SymbolDict)
else: 
    print("solved without using quantum")

# #Do it again with size assumption 33667,8,9
print()
number = Preprocessing(55,3,4)
# create clauses print them out
number.create_clauses()
for i in range(len(number.clauses)):
    print(number.clauses[i])
print()

# simplify clauses and print them out
number.simplify_clauses()
for i in range(len(number.clauses)):
    print(number.clauses[i])
print()

#get hamiltonian pauli terms
Holder = getHamiltonianCoeffs(number.clauses)

#create a dictionary with an index
SymbolDict = {}
index = 0

#populate dictioanry with key = symbolvalue and value = index
for variable in list(Holder.free_symbols):
    symbolValue = str(variable)
    if (symbolValue not in SymbolDict.keys()):
        SymbolDict[symbolValue] = index
        index+=1
print(SymbolDict)

#change it into qubo form
for variable in list(Holder.free_symbols):
    Holder = Holder.subs(variable, str('q('+str(SymbolDict.get(str(variable)))+')'))
print(Holder)

#convert it to a string and evaluate it
string_Holder = str(Holder)
costHamiltonian = eval(string_Holder)
print(costHamiltonian)

#Run the qaoa
if Holder != 0:
    step = 4
    result = vqe.Vqe(vqe.QaoaAnsatz(costHamiltonian, step)).run() 
    resultCleanUp(result, number, SymbolDict)
else: 
    print("solved without using quantum")


#Get Hamiltonian Coeefs

#Create a symbol dictionary

#plot results
# plot_qubits(1e5)