import commands
class Command:
    def __init__(self, name, func):
        self.name = name
        self.func = func