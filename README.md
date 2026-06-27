   # 🚀 C-Subset Web Compiler Engine

A fully functional, web-based compiler for a custom subset of the C programming language. This project translates source code into Intermediate Code (Three-Address Code) and provides a deep dive into the four major phases of compiler construction.

![Web Interface UI](https://via.placeholder.com/800x400.png?text=Modern+Compiler+Web+UI)

## 📋 Table of Contents
- [Overview](#overview)
- [Architecture & Modules](#architecture--modules)
- [Supported Language Features](#supported-language-features)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)

## 🌟 Overview
This project was built from scratch in Python to demonstrate how a compiler transforms high-level source code into a lower-level intermediate representation. It features a **custom Flask web interface** that allows users to write code and instantly visualize the underlying compiler data structures.

## ⚙️ Architecture & Modules

The compiler pipeline consists of four integrated modules:

1. **Lexical Analyzer (Scanner)**
   - **Role**: Reads raw source code and converts it into a stream of meaningful `Tokens`.
   - **Mechanism**: Implemented using a Deterministic Finite Automaton (DFA). It strips whitespace and comments, identifying keywords, operators, identifiers, and literals.
   
2. **Syntax Analyzer (Parser)**
   - **Role**: Validates that the token stream follows the grammatical rules of the language.
   - **Mechanism**: Implemented as an LL(1) Table-Driven Predictive Parser. It builds an **Abstract Syntax Tree (AST)** / Parse Tree, dropping tokens into "Panic Mode" if syntax errors are found.

3. **Semantic Analyzer (Symbol Table Manager)**
   - **Role**: Ensures the code makes logical sense (e.g., variables are declared before use, scope management).
   - **Mechanism**: Maintains a **Symbol Table** that tracks variable names, data types, and memory scopes.

4. **Intermediate Code Generator (ICG)**
   - **Role**: Translates the Parse Tree into an assembly-like language.
   - **Mechanism**: Generates **Three-Address Code (TAC)**, which breaks complex arithmetic and nested `if/else` logic into simple, sequential instructions with temporary variables (e.g., `t1`, `t2`) and `goto` jumps.

## 💻 Supported Language Features

This compiler supports a specific subset of C:
* **Data Types**: `int`, `float`, `char`, `void`
* **Arithmetic**: `+`, `-`, `*`, `/`
* **Relational / Logical Operators**: `<`, `>`, `<=`, `>=`, `==`, `!=`, `&&`, `||`
* **Control Flow**: `if`, `else if`, `else`, `while`
* **Functions**: Supports function definitions and a main entry point (`void main()`).

## 🚀 Getting Started

### Prerequisites
* Python 3.8+
* `pip` package manager

### Installation & Execution
1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the web server:
   ```bash
   python app.py
   ```
3. Open your browser and navigate to: **`http://localhost:5000`**

Alternatively, compile files directly from the CLI:
```bash
python main.py inputs/hello.c
```

## 📂 Project Structure

```text
compiler-construction-main/
├── app.py                # Flask Web Backend
├── main.py               # CLI Entry Point
├── requirements.txt      # Project Dependencies
├── templates/
│   └── index.html        # Web UI Frontend
├── modules/
│   └── compiler/         # Core Compiler Engine (Scanner, Parser, ICG)
├── grammar/              # CFG Definitions & LL(1) Rules
├── inputs/               # Sample C Source Files
├── outputs/              # Generated Artifacts (Parse Trees, Tokens, TAC)
└── errors/               # Lexical and Syntax Error Logs
```
