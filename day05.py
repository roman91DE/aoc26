#!/usr/bin/env python

# In[1]:


import itertools
from math import floor
from pathlib import Path

# In[2]:


input_file = Path().cwd() / "input.txt"
assert input_file.exists()

data = [s for s in input_file.open("r").read().split()]
for button in data:
    print(button)


# In[3]:


buttons = {
    "/2": lambda x: floor(x / 2),
    "*8": lambda x: x * 8,
    "3": lambda x: 3 if x == 0 else int(f"{x}3"),
    "oct": lambda x: int(oct(x)[2:]),
    "1-9": lambda x: int(str(x).replace("1", "9")),
    "4": lambda x: 4 if x == 0 else int(f"{x}4"),
    "bksp": lambda x: int(str(x)[:-1]) if len(str(x)) > 1 else 0,
    "0-9": lambda x: int(str(x).replace("0", "9")),
    "*6": lambda x: x * 6,
}


# In[4]:


def run3(fa, fb, fc, buttons=buttons):
    x = 0
    a = buttons[fa](x)
    b = buttons[fb](a)
    c = buttons[fc](b)
    return c


def run2(fa, fb, buttons=buttons):
    x = 0
    a = buttons[fa](x)
    b = buttons[fb](a)
    return b


def run1(fa, buttons=buttons):
    x = 0
    a = buttons[fa](x)
    return a


# In[5]:


instructions3 = itertools.product(buttons.keys(), repeat=3)
instructions2 = itertools.product(buttons.keys(), repeat=2)
instructions1 = itertools.product(buttons.keys(), repeat=1)

nums3 = {run3(*args) for args in instructions3}
nums2 = {run2(*args) for args in instructions2}
nums1 = {run1(*args) for args in instructions1}
nums = nums3.union(nums2).union(nums1)
print("Part1 : ", sum(nums))
