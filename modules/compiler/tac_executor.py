import os
import re

script_dir = os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))


class TACExecutor(object):
    """Execute Three-Address Code and capture program output + execution trace."""

    BINARY_OPS = {
        "ADD": lambda a, b: a + b,
        "SUB": lambda a, b: a - b,
        "MULT": lambda a, b: a * b,
        "DIV": lambda a, b: a // b if b != 0 else 0,
        "LT": lambda a, b: 1 if a < b else 0,
        "GT": lambda a, b: 1 if a > b else 0,
        "LTE": lambda a, b: 1 if a <= b else 0,
        "GTE": lambda a, b: 1 if a >= b else 0,
        "EQ": lambda a, b: 1 if a == b else 0,
        "NE": lambda a, b: 1 if a != b else 0,
        "AND": lambda a, b: 1 if a and b else 0,
        "OR": lambda a, b: 1 if a or b else 0,
    }

    def __init__(self, tac_text, stdin_lines=None):
        self.instructions = self._parse_tac(tac_text)
        self.memory = {}
        self.stdout_lines = []
        self.line_buffer = ""
        self.trace = []
        self.max_steps = 10000
        self.stdin_lines = list(stdin_lines or [])
        self.stdin_index = 0

    @staticmethod
    def _parse_tac(tac_text):
        instructions = {}
        if not tac_text or "Failed to generate" in tac_text:
            return instructions

        pattern = re.compile(
            r"^\s*(\d+)\s*\((\w+),\s*([^,]*),\s*([^,]*),\s*([^)]*)\)",
            re.MULTILINE,
        )
        for match in pattern.finditer(tac_text):
            idx = int(match.group(1))
            opcode = match.group(2).upper()
            args = [match.group(i).strip() for i in range(3, 6)]
            instructions[idx] = (opcode, args)
        return instructions

    def _resolve_value(self, operand):
        if not operand:
            return 0
        if operand.startswith("#"):
            return int(operand[1:])
        if operand.startswith("@"):
            ptr = int(operand[1:])
            target = self.memory.get(ptr, 0)
            return self.memory.get(target, 0)
        addr = int(operand)
        return self.memory.get(addr, 0)

    def _resolve_address(self, operand):
        if not operand:
            return None
        if operand.startswith("@"):
            return self.memory.get(int(operand[1:]), 0)
        if operand.startswith("#"):
            return int(operand[1:])
        return int(operand)

    def _store(self, dest_operand, value):
        addr = self._resolve_address(dest_operand)
        if addr is not None:
            self.memory[addr] = value

    def _format_operand(self, operand):
        if not operand:
            return "_"
        if operand.startswith("#"):
            return operand
        if operand.startswith("@"):
            ptr = int(operand[1:])
            target = self.memory.get(ptr, 0)
            return f"@{ptr}->[{target}]={self.memory.get(target, 0)}"
        return f"[{operand}]={self.memory.get(int(operand), 0)}"

    def _flush_line(self):
        if self.line_buffer:
            self.stdout_lines.append(self.line_buffer)
            self.line_buffer = ""

    def _emit_text(self, text):
        text = text.replace("\\n", "\n")
        if "\n" in text:
            parts = text.split("\n")
            for i, part in enumerate(parts):
                if i == 0:
                    self.line_buffer += part
                else:
                    self._flush_line()
                    if part:
                        self.line_buffer = part
            if text.endswith("\n"):
                self._flush_line()
        else:
            self.line_buffer += text

    def _emit_value(self, value):
        self.line_buffer += str(value)

    def _read_int(self):
        if self.stdin_index < len(self.stdin_lines):
            value = int(self.stdin_lines[self.stdin_index].strip())
            self.stdin_index += 1
            return value
        return 0

    def execute(self):
        if not self.instructions:
            return {
                "stdout": "",
                "trace": "No Three-Address Code to execute.\nCompile valid source code first.",
                "success": False,
            }

        pc = min(self.instructions.keys())
        steps = 0
        self.trace.append("=== Program Execution ===\n")

        while steps < self.max_steps:
            if pc not in self.instructions:
                next_indices = [idx for idx in self.instructions if idx > pc]
                if not next_indices:
                    break
                pc = next_indices[0]
                continue

            opcode, args = self.instructions[pc]
            arg1, arg2, arg3 = args
            steps += 1
            next_pc = pc + 1

            if opcode == "PLACEHOLDER":
                self.trace.append(f"{pc:>3}  (PLACEHOLDER)")
            elif opcode == "ASSIGN":
                value = self._resolve_value(arg1)
                self._store(arg2, value)
                self.trace.append(
                    f"{pc:>3}  ASSIGN {self._format_operand(arg1)} => {self._format_operand(arg2)}"
                )
            elif opcode in self.BINARY_OPS:
                result = self.BINARY_OPS[opcode](
                    self._resolve_value(arg1),
                    self._resolve_value(arg2),
                )
                self._store(arg3, result)
                self.trace.append(
                    f"{pc:>3}  {opcode} {self._format_operand(arg1)}, "
                    f"{self._format_operand(arg2)} => {self._format_operand(arg3)}"
                )
            elif opcode == "JPF":
                condition = self._resolve_value(arg1)
                target = int(arg2)
                if not condition:
                    next_pc = target
                    self.trace.append(
                        f"{pc:>3}  JPF {self._format_operand(arg1)} is false => jump to {target}"
                    )
                else:
                    self.trace.append(
                        f"{pc:>3}  JPF {self._format_operand(arg1)} is true => continue"
                    )
            elif opcode == "JP":
                if arg1.startswith("@"):
                    self.trace.append(f"{pc:>3}  JP => return (end program)")
                    break
                else:
                    target = int(arg1)
                    next_pc = target
                    self.trace.append(f"{pc:>3}  JP => jump to {target}")
            elif opcode == "PRINT":
                value = self._resolve_value(arg1)
                self._emit_value(value)
                self.trace.append(
                    f"{pc:>3}  PRINT {self._format_operand(arg1)}  >> output: {value}"
                )
            elif opcode == "PRINT_STR":
                text = arg1[1:] if arg1.startswith("#") else arg1
                self._emit_text(text)
                self.trace.append(f"{pc:>3}  PRINT_STR \"{text.replace(chr(10), '\\\\n')}\"")
            elif opcode == "READ":
                value = self._read_int()
                self._store(arg1, value)
                self.trace.append(
                    f"{pc:>3}  READ => {self._format_operand(arg1)} = {value}"
                )
            else:
                self.trace.append(f"{pc:>3}  (skipped unknown opcode: {opcode})")

            pc = next_pc

        self._flush_line()

        if steps >= self.max_steps:
            self.trace.append("\nExecution stopped: step limit reached (possible infinite loop).")
        else:
            self.trace.append(f"\nExecution finished in {steps} step(s).")

        stdout_text = "\n".join(self.stdout_lines)
        if stdout_text:
            self.trace.append(f"\n=== Program Output ===\n{stdout_text}")
        else:
            self.trace.append(
                "\n=== Program Output ===\n(no PRINT instructions — see trace above for computed values)"
            )

        return {
            "stdout": stdout_text,
            "trace": "\n".join(self.trace),
            "success": True,
        }


def execute_tac(tac_text, stdin_lines=None):
    return TACExecutor(tac_text, stdin_lines=stdin_lines).execute()


def execute_tac_file(filepath=None):
    if filepath is None:
        filepath = os.path.join(script_dir, "outputs", "three_address_codes.txt")
    with open(filepath, "r", encoding="utf-8") as f:
        tac_text = f.read()
    return execute_tac(tac_text)
