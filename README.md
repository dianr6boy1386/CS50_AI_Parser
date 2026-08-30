# CS50_AI_Parser
## by Dyan Ahmadi

A simple natural language parser built with `nltk`. It uses a context-free
grammar (CFG) to parse English sentences into syntax trees, then extracts
all noun phrase (NP) chunks from the resulting tree.

## How it works

1. **Preprocessing** — the input sentence is tokenized, lowercased, and
   stripped of any tokens with no alphabetic characters (punctuation,
   numbers, etc.).
2. **Parsing** — `nltk.ChartParser` uses the grammar defined by
   `TERMINALS` (the words the parser knows) and `NONTERMINALS` (the
   syntactic rules) to build every valid parse tree for the sentence.
3. **NP chunking** — for each resulting tree, `np_chunk` walks the tree
   and returns every subtree labeled `NP` that does *not* itself contain
   a nested `NP` — i.e. the smallest, most specific noun phrases in the
   sentence.

## Grammar

`TERMINALS` defines the vocabulary (nouns, verbs, adjectives, adverbs,
determiners, prepositions, conjunctions) as fixed word lists.

`NONTERMINALS` defines the sentence structure:

```
S    -> NP VP | S Conj S | S Conj VP
NP   -> N | Det N | Det AdjP N | Det N PP | NP PP
AdjP -> Adj | Adj AdjP
VP   -> V | V NP | V NP PP | V PP | VP Conj VP | Adv VP | VP Adv
PP   -> P NP
```

This is enough to parse sentences with subjects, objects, stacked
adjectives, prepositional phrases, adverbs, and clauses joined by "and"
or "until."

## Usage

Install the requirements 

```bash
pip install -r requirements.txt
```

Then run the program with the sentences from the files 

```bash
python parser.py sentences/1.txt
```

The program prints every valid parse tree for the sentence, followed by
its noun phrase chunks:

```
Noun Phrase Chunks
holmes
the red armchair
he
```

### Files

- `parser.py` — the parser implementation
- `sentences/` — example sentence files used as input
- `requirements.txt` — contains the required Python librarie [`nltk`](https://www.nltk.org/)
- `README.md` — This file

## Course

Harvard University CS50's Introduction to Artificial Intelligence with Python.

Project: Parser