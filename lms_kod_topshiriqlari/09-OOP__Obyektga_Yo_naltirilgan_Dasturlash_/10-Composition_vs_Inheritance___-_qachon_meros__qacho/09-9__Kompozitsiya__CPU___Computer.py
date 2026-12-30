import sys
class CPU:
    def __init__(self, ghz): self.ghz = ghz
class Computer:
    def __init__(self, ghz): self.cpu = CPU(ghz)
    def info(self): return 'CPU: ' + str(self.cpu.ghz) + ' GHz'
print(Computer(int(sys.stdin.read().strip())).info())
