import random
import os
import time

# appends text to string generated based on markov chain approximation of a given order of english language
# final string is of length goal_length
# probabilities are counted from text files which names are given in args
# text in those files must be normalized - without interpunction and without capital letters
# 
# if save set to True, after first use probabilities are stored in text file for later use for optimization sake
# if you want to pass different files, and therefore achive different probabilities, please delete the "letter_prob.txt" file!
# same applies if you want to change the order of approximation
#
# for more details printed in terminal set verbose to True
#
# returns the string
def detector(file: str, n: int, *args: str, verbose = False, save = False):

    # probabilities are calculated if they haven't been already
    if not os.path.isfile("seq_probs.txt"):
        # stores the number of occurence of a given sequence of sybmols 
        seq_count = {}
        if verbose: print("-creating file seq_probs.txt...")
        if verbose: print("---counting sequences...")
        for file_name in args:
            with open(file_name, "r") as file:
                if verbose: print(f"-----analizing text in {file.name}...   ", end="")
                start = time.time()
                for line in file:
                    for i in range(len(line)):
                        # o is the number of symbols in sequence
                        for o in range(n):
                            if i >= o:
                                seq = line[i-o:i+1]
                                # counting the number of occurence of this particular sequence
                                if seq in seq_count: seq_count[seq] += 1
                                else: seq_count[seq] = 1
                end = time.time()
                if verbose: print(f"{round(end - start, 1)}s")


        # stores the number of occurence of a given sequence of sybmols 
        len_count = {}
        # stores only valid sequences (without numbers)
        seq_count_norm = {}

        if verbose: print("---discarding invalid sequences...   ", end="")
        start = time.time()
        for seq in seq_count:
            seq_count_norm[seq] = seq_count[seq]
            # counting number of occurence of sequences of given lengths
            l = len(seq)
            if l in len_count: len_count[l] += seq_count_norm[seq]
            else: len_count[l] = seq_count_norm[seq]
        del seq_count
        end = time.time()
        if verbose: print(f"{round(end - start, 1)}s")


        # stores probabilities
        seq_prob = {}

        # calculating unconditional probabilities
        if verbose: print("---calculating unconditional probabilities...   ", end="")
        start = time.time()
        for seq in seq_count_norm:
            l = len(seq)
            seq_prob[seq] = seq_count_norm[seq] / len_count[l]
            # calculating probabilities of sequences of length n with unkonown n-th symbol
            # for example P("ea*")
            if l > 1:
                # changing the last symbol to *
                new_seq = list(seq)
                new_seq[l-1] = "*"
                new_seq = ''.join(new_seq)
                if new_seq in seq_prob: seq_prob[new_seq] += seq_prob[seq]
                else: seq_prob[new_seq] = seq_prob[seq]
        del seq_count_norm
        end = time.time()
        if verbose: print(f"{round(end - start, 1)}s")


        # saving probabilities to a file
        if verbose: print("---saving probabilities to a file...   ", end="")
        start = time.time()
        with open("seq_probs.txt", "w") as file:
            for seq in seq_prob:
                file.write(f"{seq};{seq_prob[seq]}\n")
            file.write("*;1\n")
        end = time.time()
        if verbose: print(f"{round(end - start, 1)}s")


    # reads the probabilities from the file
    if verbose: print("-reading from the file seq_probs.txt...   ", end="")
    start = time.time()
    seq_prob = {}
    with open("seq_probs.txt", 'r') as file:
        for line in file:
            seq, prob = line.split(";")
            seq_prob[seq] = float(prob)
    end = time.time()
    if verbose: print(f"{round(end - start, 1)}s")


    # TODO
    '''# conditional probabilities
    if not os.path.isfile("joint_probs.txt"):
        cond_probs = []
        for seq in seq_prob:
            seq_star = list(seq)
            seq_star[-1] = "*"
            seq_star = ''.join(seq_star)
            cond_probs[]'''



string = detector("", 5, "norm_wiki_en.txt", verbose=True, save=True)
print(string)