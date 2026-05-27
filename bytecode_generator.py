class BytecodeGenerator:
    def __init__(self):
        self.bytecode = []
        self.constants = []
        self.variables = {}
        self.label_counter = 0

    def _new_label(self):
        self.label_counter += 1
        return f"L{self.label_counter}"

    def generate(self, ast):
        self._walk(ast)
        return self.bytecode

    def _walk(self, node):
        if node is None:
            return  # Skip invalid or empty nodes

        if node[0] == 'program':
            for statement in node[1]:
                self._walk(statement)

        elif node[0] == 'assign':
            var_name = node[1]
            expression = node[2]
            self._walk(expression)
            self.bytecode.append(('STORE', var_name))

        elif node[0] == 'print':
            expression = node[1]
            self._walk(expression)
            self.bytecode.append(('PRINT',))

        elif node[0] == '+':
            self._walk(node[1])
            self._walk(node[2])
            self.bytecode.append(('ADD',))

        elif node[0] == '-':
            self._walk(node[1])
            self._walk(node[2])
            self.bytecode.append(('SUB',))

        elif node[0] == '*':
            self._walk(node[1])
            self._walk(node[2])
            self.bytecode.append(('MUL',))

        elif node[0] == '/':
            self._walk(node[1])
            self._walk(node[2])
            self.bytecode.append(('DIV',))

        elif node[0] == 'if':
            condition = node[1]
            if_block = node[2]
            elif_else_blocks = node[3]

            end_label = self._new_label()

            # Process the condition and the main 'if' block
            self._walk(condition)
            false_label = self._new_label()
            self.bytecode.append(('JUMP_IF_FALSE', false_label))
            for stmt in if_block:
                self._walk(stmt)
            self.bytecode.append(('JUMP', end_label))
            self.bytecode.append(('LABEL', false_label))

            # Process 'elif' and 'else' blocks
            for elif_else in elif_else_blocks:
                if elif_else[0] == 'elif':
                    elif_condition = elif_else[1]
                    elif_block = elif_else[2]
                    self._walk(elif_condition)
                    next_label = self._new_label()
                    self.bytecode.append(('JUMP_IF_FALSE', next_label))
                    for stmt in elif_block:
                        self._walk(stmt)
                    self.bytecode.append(('JUMP', end_label))
                    self.bytecode.append(('LABEL', next_label))
                elif elif_else[0] == 'else':
                    else_block = elif_else[1]
                    # No condition to check for 'else'
                    for stmt in else_block:
                        self._walk(stmt)

            # Add the final end label
            self.bytecode.append(('LABEL', end_label))



        elif node[0] == '<':
            self._walk(node[1])
            self._walk(node[2])
            self.bytecode.append(('LT',))
        elif node[0] == '>':
            self._walk(node[1])
            self._walk(node[2])
            self.bytecode.append(('GT',))
        elif node[0] == '==':
            self._walk(node[1])
            self._walk(node[2])
            self.bytecode.append(('EQ',))

        elif node[0] == 'const':
            value = node[1]
            self.bytecode.append(('LOAD_CONST', value))

        elif node[0] == 'var':
            var_name = node[1]
            self.bytecode.append(('LOAD_VAR', var_name))