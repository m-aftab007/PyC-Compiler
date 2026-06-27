import sys
import os
from flask import Flask, request, jsonify, render_template

# Add the compiler module to sys.path so its internal imports work
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "modules", "compiler"))

from parser import main as parser_main
from tac_executor import execute_tac

app = Flask(__name__)

# Absolute paths
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
INPUTS_DIR = os.path.join(ROOT_DIR, "inputs")
OUTPUTS_DIR = os.path.join(ROOT_DIR, "outputs")
ERRORS_DIR = os.path.join(ROOT_DIR, "errors")

def read_file(filepath):
    if not os.path.exists(filepath):
        return ""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/compile", methods=["POST"])
def compile_code():
    data = request.get_json()
    if not data or "code" not in data:
        return jsonify({"error": "No code provided"}), 400

    code = data["code"]
    
    # Save to temp file
    temp_file = os.path.join(INPUTS_DIR, "temp_web.c")
    with open(temp_file, "w", encoding="utf-8") as f:
        f.write(code)

    try:
        result = parser_main(temp_file)
        lex_errors = result["lex_errors"]
        syn_errors = result["syn_errors"]

        if result["has_errors"]:
            skipped = "Not generated — fix lexical or syntax errors first."
            return jsonify({
                "success": True,
                "has_errors": True,
                "parse_tree": skipped,
                "tokens": skipped,
                "symbol_table": skipped,
                "tac": skipped,
                "program_output": skipped,
                "lex_errors": lex_errors,
                "syn_errors": syn_errors,
            })

        parse_tree = read_file(os.path.join(OUTPUTS_DIR, "parse_tree.txt"))
        tokens = read_file(os.path.join(OUTPUTS_DIR, "tokens.txt"))
        symbol_table = read_file(os.path.join(OUTPUTS_DIR, "symbol_table.txt"))
        tac = read_file(os.path.join(OUTPUTS_DIR, "three_address_codes.txt"))

        execution = execute_tac(
            tac,
            stdin_lines=[ln for ln in data.get("program_input", "").splitlines() if ln.strip()],
        )
        program_output = execution["stdout"] or "Program produced no output."
        execution_trace = execution["trace"]

        output_file = os.path.join(OUTPUTS_DIR, "program_output.txt")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(program_output)

        return jsonify({
            "success": True,
            "has_errors": False,
            "parse_tree": parse_tree,
            "tokens": tokens,
            "symbol_table": symbol_table,
            "tac": tac,
            "program_output": program_output,
            "execution_trace": execution_trace,
            "lex_errors": lex_errors,
            "syn_errors": syn_errors,
        })
        
    except Exception as e:
        return jsonify({"error": str(e), "success": False}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
