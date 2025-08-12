class InstructionParser:
    def __init__(self, filename):
        self.instructions = []
        with open(filename) as f:
            for line in f:
                parts = line.strip().split(',')
                self.instructions.append(parts)

                