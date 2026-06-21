import os
os.environ["PATH"] += os.pathsep + 'C:/Program Files/Graphviz/bin/'  # Ensure Graphviz is in the system PATH

from collections import defaultdict
from graphviz import Digraph

class DFA:
    def __init__(self, states, alphabet, transitions, start_state, accept_states):
        """
        Constructor to initialize the DFA with the provided components.
        
        Parameters:
        - states: A set of state names, e.g., {'A', 'B', 'C'}
        - alphabet: A set of input symbols, e.g., {'0', '1'}
        - transitions: A dictionary representing state transitions
                       Example: {'A': {'0': 'B', '1': 'C'}, ...}
        - start_state: The state where the DFA starts processing (e.g., 'A')
        - accept_states: A set of final (accepting) states (e.g., {'C', 'D'})
        """
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.start_state = start_state
        self.accept_states = accept_states

    def minimize(self):
        """
        Minimize the DFA using Hopcroft's algorithm. This process partitions the states into
        distinguishable groups and merges equivalent states.

        Returns:
        A new minimized DFA object.
        """
        # Step 1: Initialize the partition with accepting and non-accepting states
        P = [frozenset(self.accept_states), frozenset(self.states - self.accept_states)]
        W = P.copy()  # Worklist for further refinement

        # Step 2: Refine the partition by examining transitions
        while W:
            A = W.pop(0)  # Choose a partition for splitting

            # Step 3: Split partitions based on transitions for each input symbol
            for c in self.alphabet:
                X = set()
                for state in self.states:
                    if self.transitions[state].get(c) in A:
                        X.add(state)
                if not X:
                    continue

                new_P = []
                for Y in P:
                    intersect = Y & X
                    difference = Y - X
                    if intersect and difference:
                        # Split the partition into two groups
                        new_P.append(intersect)
                        new_P.append(difference)

                        # Add the smaller group to the worklist
                        if Y in W:
                            W.remove(Y)
                            W.append(intersect)
                            W.append(difference)
                        else:
                            if len(intersect) <= len(difference):
                                W.append(intersect)
                            else:
                                W.append(difference)
                    else:
                        new_P.append(Y)

                P = new_P  # Update partition list

        # Step 4: Create a state map for the minimized DFA
        state_map = {}
        new_states = set()
        new_accept_states = set()
        for group in P:
            repr_state = next(iter(group))  # Pick one state to represent the group
            new_states.add(repr_state)
            for state in group:
                state_map[state] = repr_state
            if group & self.accept_states:
                new_accept_states.add(repr_state)

        # Step 5: Build the transition table for the minimized DFA
        new_transitions = defaultdict(dict)
        for state in new_states:
            for symbol in self.alphabet:
                original_next = self.transitions[state][symbol]
                new_transitions[state][symbol] = state_map[original_next]

        # Step 6: Update the start state for the minimized DFA
        new_start_state = state_map[self.start_state]

        # Return the new minimized DFA
        return DFA(
            states=new_states,
            alphabet=self.alphabet,
            transitions=new_transitions,
            start_state=new_start_state,
            accept_states=new_accept_states
        )

    def visualize(self, title="DFA"):
        """
        Create a Graphviz Digraph object to visualize the DFA.

        Parameters:
        - title: A string representing the label for the graph

        Returns:
        A Graphviz Digraph object that can be rendered as an image.
        """
        dot = Digraph()
        dot.attr(rankdir='LR')  # Layout the nodes from left to right
        dot.attr('node', shape='point')  # Add a starting point node
        dot.node('start')

        # Step 1: Add nodes for each state, marking accepting states with double circles
        for state in self.states:
            if state in self.accept_states:
                dot.node(state, shape='doublecircle')  # Accepting state
            else:
                dot.node(state, shape='circle')  # Regular state

        dot.edge('start', self.start_state)  # Add an edge from the start to the start state

        # Step 2: Add transition edges between states, including labels for the symbols
        transition_map = defaultdict(list)
        for src in self.transitions:
            for symbol, dst in self.transitions[src].items():
                transition_map[(src, dst)].append(symbol)

        for (src, dst), symbols in transition_map.items():
            dot.edge(src, dst, label=', '.join(sorted(symbols)))

        # Add additional Graphviz attributes (title, font size)
        dot.attr(label=title)
        dot.attr(fontsize='20')
        return dot

    def __str__(self):
        """
        Return a string representation of the DFA, displaying its components.
        """
        output = []
        output.append("States: " + ", ".join(sorted(self.states)))
        output.append("Alphabet: " + ", ".join(sorted(self.alphabet)))
        output.append("Start state: " + self.start_state)
        output.append("Accept states: " + ", ".join(sorted(self.accept_states)))
        output.append("Transitions:")
        for state in sorted(self.transitions.keys()):
            for symbol in sorted(self.transitions[state].keys()):
                output.append(f"  {state} --{symbol}--> {self.transitions[state][symbol]}")
        return "\n".join(output)


def get_dfa_from_user():
    """
    Prompt the user to manually input DFA components at runtime.
    This function collects user input for the following DFA components:
    - States
    - Alphabet
    - Transition table
    - Start state
    - Accept states

    Returns:
    A DFA object based on the user's input.
    """
    print("Enter the states (comma separated):")
    states = set(input().strip().split(','))  # Read states as a set of strings

    print("Enter the alphabet symbols (comma separated):")
    alphabet = set(input().strip().split(','))  # Read alphabet as a set of symbols

    print("Enter the start state:")
    start_state = input().strip()  # Read start state

    print("Enter the accepting states (comma separated):")
    accept_states = set(input().strip().split(','))  # Read accepting states as a set

    print("Define the transition table:")
    transitions = defaultdict(dict)
    # Loop through each state and symbol to define transitions
    for state in states:
        for symbol in alphabet:
            while True:
                print(f"Transition from state {state} on input '{symbol}':")
                dest = input().strip()  # Get the destination state for this transition
                if dest in states:
                    transitions[state][symbol] = dest  # Store valid transition
                    break
                else:
                    print("Invalid destination state. Try again.")  # Prompt again if invalid state

    # Return the constructed DFA object
    return DFA(states, alphabet, transitions, start_state, accept_states)


if __name__ == "__main__":
    """
    Main driver function to execute the DFA minimization tool.
    Prompts the user to input a DFA, prints the original and minimized DFA,
    and generates Graphviz visualizations for both.
    """
    print("==== DFA Minimization Tool ====")
    # Get the DFA input from the user
    dfa = get_dfa_from_user()

    print("\nOriginal DFA:")
    print(dfa)  # Print the original DFA

    # Visualize and render the original DFA to a file
    dfa.visualize("Original DFA").render('original_dfa', view=True, format='png')

    print("\nMinimized DFA:")
    minimized_dfa = dfa.minimize()  # Minimize the DFA using Hopcroft's algorithm
    print(minimized_dfa)  # Print the minimized DFA

    # Visualize and render the minimized DFA to a file
    minimized_dfa.visualize("Minimized DFA").render('minimized_dfa', view=True, format='png')