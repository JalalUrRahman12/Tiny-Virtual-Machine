class TinyVirtualMachine:
    def __init__(self):
        self.stack = []
        self.variables = {}
        self.pc = 0  # Program counter
        self.labels = {}

    def execute(self, bytecode):
        """Executes a list of bytecode instructions."""
        # First pass to resolve labels
        for idx, instruction in enumerate(bytecode):
            if instruction[0] == 'LABEL':
                self.labels[instruction[1]] = idx

        # Second pass to execute bytecode
        self.pc = 0
        while self.pc < len(bytecode):
            instruction = bytecode[self.pc]
            operation = instruction[0]

            if operation == 'LOAD_CONST':
                value = instruction[1]
                self.stack.append(value)

            elif operation == 'STORE':
                variable_name = instruction[1]
                value = self.stack.pop()
                self.variables[variable_name] = value

            elif operation == 'LOAD_VAR':
                variable_name = instruction[1]
                if variable_name in self.variables:
                    self.stack.append(self.variables[variable_name])
                else:
                    raise ValueError(f"Undefined variable '{variable_name}'")

            elif operation in {'ADD', 'SUB', 'MUL', 'DIV'}:
                b = self.stack.pop()
                a = self.stack.pop()
                if operation == 'ADD':
                    self.stack.append(a + b)
                elif operation == 'SUB':
                    self.stack.append(a - b)
                elif operation == 'MUL':
                    self.stack.append(a * b)
                elif operation == 'DIV':
                    self.stack.append(a / b)

            elif operation == 'LT':
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a < b)

            elif operation == 'GT':
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a > b)

            elif operation == 'EQ':
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a == b)

            # elif operation == 'JUMP_IF_FALSE':
            #     condition = self.stack.pop()
            #     if not condition:
            #         self.pc = self.labels[instruction[1]]
            #         continue
            elif operation == 'JUMP_IF_FALSE':
                if not self.stack:
                    raise ValueError("Condition for JUMP_IF_FALSE is missing from the stack")
                condition = self.stack.pop()
                if not condition:
                    self.pc = self.labels[instruction[1]]
                    continue

            elif operation == 'JUMP':
                self.pc = self.labels[instruction[1]]
                continue

            elif operation == 'PRINT':
                value = self.stack.pop()
                print(value)

            elif operation == 'LABEL':
                pass  # Labels are handled in the first pass

            else:
                raise ValueError(f"Unknown instruction '{operation}'")

            self.pc += 1

if __name__ == "__main__":
    from bytecode_output import bytecode

    print("Executing Bytecode...")
    vm = TinyVirtualMachine()
    vm.execute(bytecode)