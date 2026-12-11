from setuptools import setup, find_packages

setup(
    name="eagerIgloo",
    version="0.2.4",
    packages=find_packages(),
    install_requires=[
        "pandas>=2.1.0",
        "numpy>=1.26.0",
        "matplotlib>=3.8.0",
    ],
)
