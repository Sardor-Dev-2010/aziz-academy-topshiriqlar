import sys
age=int(sys.stdin.read().strip())
try:
    assert 0<=age<=120, 'notogri'
    print('qabul')
except AssertionError as e: print(e)
