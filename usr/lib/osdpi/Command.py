registry = {}

class Command:
    def __init__(self, name, func):
        self.name = name
        self.func = func
        registry[name] = self

from . import commands

Command("install", commands.install)
Command("remove", commands.remove)
Command("version", commands.version)
Command("cleanup", commands.cleanup)