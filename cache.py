class Cache:
    def __init__(self):
        self.enabled = False
        self.data = {}

    def access(self, address, memory_bus):
        if not self.enabled:
            return memory_bus.read(address)
        if address not in self.data:
            self.data[address] = memory_bus.read(address)
        return self.data[address]
    
    def write(self, address, value, memory_bus):
        if self.enabled:
            self.data[address] = value
        memory_bus.write(address, value)

    def flush(self):
        self.data.clear()

        