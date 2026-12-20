from setuptools import find_packages,setup
from typing import List

hyphen='-e.'
def get_requirements(file_path:str)->List[str]:
    requuirements=[]
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        [req.replace("\n","")for req in requirements ]
        if hyphen in requirements:
            requirements.remove(hyphen)
setup(
name='ML_project',
version="0.0.1",
author='mustafa',
author_email='mdmustafa7897@gmail.com',
packages=find_packages(),
install_requires=get_requirements('requirements.txt')
)