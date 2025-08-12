from cpu_data import CPU
from instruction_parser import InstructionParser
from memory_bus import MemoryBus
from register_file import RegisterFile
from cache import Cache

def main():
    memory = MemoryBus()
    memory.load_data("data_input.txt")

    register_file = RegisterFile()
    cache = Cache()
    
    parser = InstructionParser("instruction_input.txt")
    instructions = parser.instructions

    cpu = CPU(instructions, register_file, memory, cache)
    cpu.run()

if __name__ == "__main__":
    main()
    