from setuptools import setup, find_packages
from Cython.Build import cythonize
from Cython.Compiler import Options

Options.docstrings = True
Options.annotate = True

setup(
    name='python-template',
    version='0.0.0',
    packages=find_packages(),
    ext_modules = cythonize('python-template/**/*.pyx')
)

