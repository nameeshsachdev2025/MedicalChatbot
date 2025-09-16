#for importing another packages locally from one file to another in virtual env
from setuptools import find_packages,setup
setup(
    name="Generative AI project",
    version="0.0.0",
    author="Nameesh Sachdev",
    author_email="nameeshsachdev@gmail.com",
    packages=find_packages(),
    install_requires=[]

)