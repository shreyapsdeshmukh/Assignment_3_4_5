#strings are immutable

name = "Python"
name = name + " world"

print(name) 


name = "Python"
name[0] = "x" 

#
"""
Python world
Traceback (most recent call last):
  File "c:\Users\shivam\OneDrive\Desktop\Python Assignments\Ass4.Ques4.py", line 10, in <module>
    name[0] = "x"
    ~~~~^^^
TypeError: 'str' object does not support item assignment
"""