# Compiler Construction: Viva & Presentation Guide

This document is designed to help you prepare for your academic presentation (Viva). It contains the core concepts of your project and the most likely questions your professors will ask you.

---

## 🎯 The "Elevator Pitch" (How to introduce your project)
*"My project is a custom compiler built from scratch in Python for a subset of the C programming language. It takes source code and processes it through four main phases: Lexical Analysis, Syntax Analysis, Semantic Analysis, and Intermediate Code Generation. To make it accessible, I built a Flask-based web interface where a user can type code and instantly visualize the Tokens, Parse Tree, Symbol Table, and Three-Address Code in real-time."*

---

## 🧠 Core Viva Questions & Answers

### 1. What parsing technique did you use?
**Answer:** The compiler uses an **LL(1) Table-Driven Predictive Parser** (Top-Down Parsing). 
*Follow-up detail:* The grammar rules are defined in `grammar.txt`. The parser uses a parsing table (`parse_table.py`) to decide which production rule to apply based on the current non-terminal on the stack and the next token (lookahead of 1) from the scanner.

### 2. How does your Lexical Analyzer (Scanner) work?
**Answer:** The scanner reads the raw text character-by-character and uses a **Deterministic Finite Automaton (DFA)** to group characters into meaningful `Tokens`. It strips out whitespace and comments, and categorizes strings into keywords (like `int`, `while`), identifiers, numbers, and symbols. If it encounters an invalid character, it enters an error state and flags a lexical error.

### 3. What is the purpose of the Symbol Table in your project?
**Answer:** The Symbol Table is part of the Semantic Analyzer. It acts as a memory database that keeps track of user-defined identifiers (like variable names). It stores the variable's name and scope, ensuring that if a user tries to use an undeclared variable, the compiler can catch it.

### 4. What is Three-Address Code (TAC) and why generate it?
**Answer:** TAC is an Intermediate Representation (IR) of the code. Real machine code is too complex to generate directly from a Parse Tree. TAC breaks complex expressions (like `total = a + b + c`) into simple instructions that use at most three addresses (e.g., `t1 = a + b`, `total = t1 + c`). This makes it significantly easier to perform code optimization and eventually generate machine code.

### 5. How do you handle errors?
**Answer:** 
- **Lexical Errors:** Handled by the Scanner DFA. If a character doesn't fit any valid token path, it triggers an error.
- **Syntax Errors:** Handled by the LL(1) parser. If the parser's stack expects a specific token (like a `;`) but receives something else, it logs a syntax error. It uses **Panic Mode Recovery**—dropping tokens until it finds a synchronizing token so it can continue parsing the rest of the file rather than crashing immediately.

### 6. Why Python for a C-compiler?
**Answer:** Python is an excellent tool for text processing and prototyping. Features like dictionaries and string manipulation make building DFA transition tables and Parse Trees (using the `anytree` library) highly efficient and readable compared to doing it in C or C++. 

### 7. How does the Web Interface work?
**Answer:** The web interface is powered by **Flask**. When the user clicks "Compile", the frontend sends the C-code via an asynchronous API (`POST /compile`) to the backend. The backend writes the code to a temporary file, runs the Python compiler engine on it, reads the resulting `outputs/` text files (like `parse_tree.txt` and `three_address_codes.txt`), and sends them back as JSON to be displayed on the screen dynamically.

---

## 📊 Presentation Tips
1. **Live Demo:** Start your presentation with a live demo of the Web Interface. Type in the code snippet below and show how it instantly updates the tabs. This provides an immediate "wow" factor.
2. **Show the TAC:** Professors love seeing Three-Address Code. Deliberately show an `if / else` statement and point out the `goto` jumps in your TAC output.
3. **Show an Error:** Purposely forget a semicolon or type an invalid character (like `"`) to show that your compiler's Panic Mode and Error catching actually work.

```c
// Paste this during your demo
void main() {
    float total, average;
    total = 45.0 + 67.0 + 80.0;
    average = total / 3.0;

    if (average >= 90.0)
        grade = 'A' ;
    else
        grade = 'B' ;
}
```
