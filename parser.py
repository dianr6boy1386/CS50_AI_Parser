import nltk
import sys

TERMINALS = """
Adj -> "country" | "dreadful" | "enigmatical" | "little" | "moist" | "red"
Adv -> "down" | "here" | "never"
Conj -> "and" | "until"
Det -> "a" | "an" | "his" | "my" | "the"
N -> "armchair" | "companion" | "day" | "door" | "hand" | "he" | "himself"
N -> "holmes" | "home" | "i" | "mess" | "paint" | "palm" | "pipe" | "she"
N -> "smile" | "thursday" | "walk" | "we" | "word"
P -> "at" | "before" | "in" | "of" | "on" | "to"
V -> "arrived" | "came" | "chuckled" | "had" | "lit" | "said" | "sat"
V -> "smiled" | "tell" | "were"
"""

NONTERMINALS = """
S -> NP VP | S Conj S | S Conj VP
NP -> N | Det N | Det AdjP N | Det N PP | NP PP
AdjP -> Adj | Adj AdjP
VP -> V | V NP | V NP PP | V PP | VP Conj VP | Adv VP | VP Adv
PP -> P NP
"""

grammar = nltk.CFG.fromstring(NONTERMINALS + TERMINALS)
parser = nltk.ChartParser(grammar)


def main():

    # If filename specified, read sentence from file
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f:
            s = f.read()

    # Otherwise, get sentence as input
    else:
        s = input("Sentence: ")

    # Convert input into list of words
    s = preprocess(s)

    # Attempt to parse sentence
    try:
        trees = list(parser.parse(s))
    except ValueError as e:
        print(e)
        return
    if not trees:
        print("Could not parse sentence.")
        return

    # Print each tree with noun phrase chunks
    for tree in trees:
        tree.pretty_print()

        print("Noun Phrase Chunks")
        for np in np_chunk(tree):
            print(" ".join(np.flatten()))


def preprocess(sentence):
    """
    Convert `sentence` to a list of its words.
    Pre-process sentence by converting all characters to lowercase
    and removing any word that does not contain at least one alphabetic
    character.
    """
    # nltk.word_tokenize splits a raw string into a list of word/punctuation
    # tokens. It's smarter than sentence.split() because it separates
    # punctuation from words (e.g. "Holmes," -> ["Holmes", ","]).
    words = nltk.word_tokenize(sentence)
    
    processed = []
    for word in words:
        # .lower() because all characters must be converted to lowercase
        word = word.lower()
        # if even one character in the word is a letter in the alphabet
        # return true and put it in processed 
        if any(character.isalpha() for character in word):
            processed.append(word)
    return processed        


def np_chunk(tree):
    """
    Return a list of all noun phrase chunks in the sentence tree.
    A noun phrase chunk is defined as any subtree of the sentence
    whose label is "NP" that does not itself contain any other
    noun phrases as subtrees.
    """
    chunks = []
    # Look at every NP in the tree. For each one, peek inside it. 
    # If there's another NP hiding inside, throw it away 
    # it's too big. If nothing's inside it but plain words, 
    # keep it that's a chunk.
    for subtree in tree.subtrees():
        if subtree.label() == "NP":
            nested_up = False
            for descendant in subtree.subtrees():
                if descendant.label() == "NP" and descendant != subtree:
                    nested_up = True
                    break
            if not nested_up:
                chunks.append(subtree)
    return chunks
            


if __name__ == "__main__":
    main()
