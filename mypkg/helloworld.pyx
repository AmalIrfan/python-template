import cython
from cython.cimports.libc.stdio import printf

def hello() -> cython.void:
    printf("Hello, World!\n")
    return
