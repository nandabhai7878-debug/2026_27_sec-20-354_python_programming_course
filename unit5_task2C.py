# Creating a user-defined module
import types

mymodule = types.ModuleType("mymodule")

def greet(name):
    print("Hello", name)

mymodule.greet = greet

# Importing and using the module
import sys
sys.modules["mymodule"] = mymodule

import mymodule

mymodule.greet("Krishna")