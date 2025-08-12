class CPU:
    def __init__(self, instructions, register_file, memory_bus, cache):
        self.instructions = instructions
        self.registers = register_file
        self.memory = memory_bus
        self.cache = cache
        self.pc = 0  # program counter (starts at 0)

    def run(self):
        while self.pc < len(self.instructions):
            instr = self.instructions[self.pc]
            self.execute(instr)
            if instr[0] == "HALT":
                print("Execution halted.")
                break

    def execute(self, instr):
        op = instr[0]
        print(f"Executing: {instr}")
        
        if op == "ADD":
            rd, rs, rt = int(instr[1][1:]), int(instr[2][1:]), int(instr[3][1:])
            self.registers.set(rd, self.registers.get(rs) + self.registers.get(rt))
            self.pc += 1

        elif op == "ADDI":
            rt, rs, imm = int(instr[1][1:]), int(instr[2][1:]), int(instr[3])
            self.registers.set(rt, self.registers.get(rs) + imm)
            self.pc += 1

        elif op == "SUB":
            rd, rs, rt = int(instr[1][1:]), int(instr[2][1:]), int(instr[3][1:])
            self.registers.set(rd, self.registers.get(rs) - self.registers.get(rt))
            self.pc += 1

        elif op == "SLT":
            rd, rs, rt = int(instr[1][1:]), int(instr[2][1:]), int(instr[3][1:])
            self.registers.set(rd, 1 if self.registers.get(rs) < self.registers.get(rt) else 0)
            self.pc += 1

        elif op == "BNE":
            rs, rt, offset = int(instr[1][1:]), int(instr[2][1:]), int(instr[3])
            if self.registers.get(rs) != self.registers.get(rt):
                self.pc += 1 + offset
            else:
                self.pc += 1

        elif op == "J":
            target = int(instr[1])
            self.pc = target

        elif op == "JAL":
            target = int(instr[1])
            self.registers.set(7, self.pc + 1)  # R7 = return address
            self.pc = target

        elif op == "LW":
            rt, offset_reg = int(instr[1][1:]), instr[2]
            offset, rs = offset_reg.split('(')
            offset = int(offset)
            rs = int(rs[1:-1])
            addr = self.registers.get(rs) + offset
            self.registers.set(rt, self.cache.access(addr, self.memory))
            self.pc += 1

        elif op == "SW":
            rt, offset_reg = int(instr[1][1:]), instr[2]
            offset, rs = offset_reg.split('(')
            offset = int(offset)
            rs = int(rs[1:-1])
            addr = self.registers.get(rs) + offset
            self.cache.write(addr, self.registers.get(rt), self.memory)
            self.pc += 1

        elif op == "CACHE":
            code = int(instr[1])
            if code == 0:
                self.cache.enabled = False
            elif code == 1:
                self.cache.enabled = True
            elif code == 2:
                self.cache.flush()
            self.pc += 1

        elif op == "HALT":
            pass  # Do nothing, will break the loop

        else:
            print(f"Unknown instruction: {op}")
            self.pc += 1
