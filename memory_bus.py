class MemoryBus:
    def __init__(self):
        self.memory = {}

    def load_data(self, filename):
        with open(filename) as f:
            for line in f:
                addr, val = map(int, line.strip().split(','))
                self.memory[addr] = val

    def read(self, address):
        return self.memory.get(address, 0)
    
    def write(self, address, value):
        self.memory[address] = value
        