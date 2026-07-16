# DFA Minimization Tool

A Python-based interactive tool that takes a Deterministic Finite Automaton (DFA) from the user, minimizes it using **Hopcroft's Algorithm**, and generates visual state-transition diagrams for both the original and minimized DFAs.

This project was developed as part of the Theory of Automata (TOA) course.

---

## 🚀 Features

* **Interactive CLI Input**: Easily input DFA components (States, Alphabet, Start State, Accepting States, and Transitions) with built-in validation for transition destinations.
* **DFA Minimization**: Implements **Hopcroft's DFA Minimization Algorithm** to partition states into equivalence classes, merging indistinguishable states to form a minimal state DFA.
* **Graphviz Visualizations**: Automatically generates and renders clean, readable visual graphs (`.png` and source files) of both the original and minimized DFAs.
* **Textual Output**: Displays a detailed textual representation of states, alphabet, start state, accept states, and all state transitions in the console.

---

## 🛠️ Technology Stack

* **Language**: Python 3.x
* **Libraries**: 
  * `graphviz` (Python library for graph visualization)
  * `collections` (`defaultdict` for efficient transition table mapping)

---

## 📐 How the Algorithm Works (Hopcroft's Algorithm)

Hopcroft's algorithm minimizes a DFA by repeatedly partitioning the set of states $S$ into groups of states that are indistinguishable from one another:

1. **Initial Partitioning ($P$)**: The algorithm starts with two initial partitions:
   * The set of all accepting/final states ($F$)
   * The set of all non-accepting states ($S \setminus F$)
2. **Refinement**: Using a worklist of partitions ($W$), the algorithm iteratively splits groups in $P$ when states within the same group transition to different partitions for the same input symbol.
3. **Termination**: The refinement process continues until no partitions can be split further.
4. **Reconstruction**: The final partitions represent the states of the minimized DFA. Transitions and start/accept states are mapped using the equivalence classes.

---

## 📋 Prerequisites & Installation

### 1. Python Dependencies
Install the Python `graphviz` package via pip:
```bash
pip install graphviz
```

### 2. Graphviz System Software
To generate the visualization images (`.png`), you must have the Graphviz software installed on your system:
* **Windows**: Download and install Graphviz from the [Official Download Page](https://graphviz.org/download/). 
  * *Note: The script is pre-configured to look for the Graphviz binaries in `C:/Program Files/Graphviz/bin/`. If you install it in a different directory, make sure to add it to your system's PATH environment variable.*
* **macOS**: Install via Homebrew:
  ```bash
  brew install graphviz
  ```
* **Linux (Ubuntu/Debian)**: Install via apt:
  ```bash
  sudo apt-get install graphviz
  ```

---

## 📖 How to Run

1. Clone or download the repository.
2. Open a terminal/command prompt in the project directory.
3. Run the Python script:
   ```bash
   python Group3_DFAMinimizationAlgo_code.py
   ```
4. Follow the interactive prompts to define your DFA.

### Example Console Input Walkthrough:
```text
Enter the states (comma separated):
A,B,C,D,E

Enter the alphabet symbols (comma separated):
0,1

Enter the start state:
A

Enter the accepting states (comma separated):
C,D

Define the transition table:
Transition from state A on input '0':
B
Transition from state A on input '1':
C
... (enter remaining transitions)
```

---

## 📊 Outputs

Upon execution, the program prints the textual representations of the original and minimized DFAs. In addition, it renders two image files in the directory:
1. `original_dfa.png` — Visual diagram of the DFA entered by the user.
2. `minimized_dfa.png` — Visual diagram of the resulting minimized DFA.

### Visualization Details:
* **Start State**: Indicated by an incoming arrow from a point node labeled `start`.
* **Accepting States**: Represented with double circles (`doublecircle`).
* **Transitions**: Indicated by directed edges labeled with the respective input symbols.
