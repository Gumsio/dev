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
# returns the string and the average length of words in the string
def markov(string: str, goal_length: int, order: int, *args: str, verbose = False, save = False):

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
                        for o in range(order):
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
            is_valid = True
            # every sequence that includes numbers must be discarded
            for symb in seq:
                if symb.isnumeric():
                    is_valid = False
                    break
            if is_valid:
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


    # generates string
    if verbose: print("-generating string...   ", end="")
    start = time.time()
    str_len = len(string)

    # array of all possible next letters
    letters = [chr(ord('a') + i) for i in range(26)]
    letters.append(" ")

    # string has less letters than it is required for approximation of given order
    if str_len < order-1:
        string_end = string
        for new_order in range(str_len+1, ):
            letter_prob = []
            string_end_star = string_end + "*"
            for letter in letters:
                # checking if probability of this sequence of letters was calulated
                seq = string_end + letter
                if seq in seq_prob:
                    letter_prob.append(seq_prob[seq]/seq_prob[string_end_star])
                else:
                    letter_prob.append(0)
            chosen = random.choices(letters, letter_prob)[0]
            string += chosen
            string_end += chosen
    else:
        string_end = string[str_len - order + 1 : str_len]

    # appending text to existing string
    for _ in range(goal_length - str_len):
        letter_prob = []
        string_end_star = string_end + "*"
        # picking next letter with 5-th order approx
        if string_end_star in seq_prob:
            for letter in letters:
                # checking if probability of this sequence of letters was calulated
                seq = string_end + letter
                if seq in seq_prob:
                    letter_prob.append(seq_prob[seq]/seq_prob[string_end_star])
                else:
                    letter_prob.append(0)
        # picking next letter with 1-st order approx
        else:
            letter_prob = [seq_prob[letter] for letter in letters]

        chosen = random.choices(letters, letter_prob)[0]
        string += chosen
        string_end = string_end[1:] + chosen
    end = time.time()
    if verbose: print(f"{round(end - start, 1)}s")

    if not save:
        if verbose: print("-deleting seq_prob.txt...   ", end="")
        start = time.time()
        os.remove("seq_probs.txt")
        end = time.time()
        if verbose: print(f"{round(end - start, 1)}s")

    
    # calculates average length of words in string
    space_num = 0
    for letter in string:
        if letter == " ":
            space_num += 1
    avg_len = goal_length / (space_num + 1)

    return string, avg_len



string1, avg1 = markov("", 100, 1, "norm_hamlet.txt", "norm_romeo_and_juliet.txt", "norm_wiki_sample.txt")
print("first-order:\t", string1)
print(f"\t\t average length = {round(avg1, 3)}\n")

string2, avg2 = markov("", 100, 3, "norm_hamlet.txt", "norm_romeo_and_juliet.txt", "norm_wiki_sample.txt")
print("third-order:\t", string2)
print(f"\t\t average length = {round(avg2, 3)}\n")

string3, avg3 = markov("probability ", 100, 5, "norm_hamlet.txt", "norm_romeo_and_juliet.txt", "norm_wiki_sample.txt")
print("fifth-order:\t", string3)
print(f"\t\t average length = {round(avg3, 3)}\n")
