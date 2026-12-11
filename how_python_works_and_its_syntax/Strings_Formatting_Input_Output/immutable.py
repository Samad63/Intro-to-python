''' (Error) '''


# name = "Jython"
# name[0] = "P"

''' fix.py '''

name = "Jython"
name = "P" + name[1:] # new object
print(name)