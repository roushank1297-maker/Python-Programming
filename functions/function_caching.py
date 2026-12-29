import time
# from functools import lru_cache
# @lru_cache(maxsize == 32)

def some_work(n):
    #some task taking n seconds
    time.sleep(n)
    return n

if __name__ == '__main__':
    print("Now running some work")
    some_work(3)
    some_work(1)
    some_work(6)
    print("Done... Calling again")
    some_work(3)
    print("Called again")


# Second example
import functools
import time

@functools.lru_cache(maxsize=None)
def fx(n):
    time.sleep(5)
    return n*5

print(fx(20))
print("done for 20")
print(fx(2))
print("done for 2")
print(fx(6))
print("done for 6")