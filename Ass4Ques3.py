#predict output

lst = [10,20,30]
tpl = (10,20,30)

lst[0] = 100
print(lst)

tpl[0] = 100        #error
print(tpl)


"""
-----output------
[100, 20, 30]
Traceback (most recent call last):
  File "c:\Users\shivam\OneDrive\Desktop\Python Assignments\Ass4Ques3.py", line 7, in <module>
    tpl[0] = 100
    ~~~^^^
TypeError: 'tuple' object does not support item assignment
"""