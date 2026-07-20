"""
# CS03B - Summer 2026
# Lab 6 - Challenge 2
# Student Name: Phwe Phwe Hlaing
# SID: 20731867
"""


def get_value(data_list, index):
    try:
        return data_list[index]

    except IndexError:
        return None


# Sample list data
my_list = ['a', 'b', 'c']
print(get_value(my_list, 0))
print(get_value(my_list, 1))
print(get_value(my_list, 5))

