from setuptools import setup,find_packages
from pathlib import Path
from typing import List
import os


def get_requirements() ->List[str]:
    requirements = []
    file_path = Path(__file__).parent/"requirements.txt"
    with open(file_path,'r',encoding='utf-8') as file:
        lines = file.readlines()
        for requirement in lines:
            requirement=requirement.strip()
            if requirement and requirement != '-e .' and not requirement.startswith('#'):
                requirements.append(requirement)
    return requirements

setup(version='0.0.1',
      name='motorinsurance',
      author='Rashid Khan',
      description="Motor Insurance Claim Probability and Severity Prediction",
      author_email='link2rashidkhan@gmail.com',
      packages=find_packages()
      install_requires=get_requirements(),)