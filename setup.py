from setuptools import setup, find_packages
from typing import List

def get_requirements() -> List[str]:
    """
    This function return the list of requirements
    """
    requirment_list: List[str] = []

    try:
        # open and read the requirments.txt file
        with open("requirements.txt") as file:
            # read line from the file
            lines = file.readlines()
            # process each line
            for line in lines:
                # stripe whitespace and newline characters
                requirment = line.strip()
                # ignore empty lines and -e .
                if requirment and requirment != "-e .": 
                    requirment_list.append(requirment)
    except FileNotFoundError:
        print("requirements.txt file not found.")
       

    return requirment_list

print(get_requirements())

setup(
    name="AI_Trip_Planner",
    version="0.1.0",
    author="Kumaran",
    author_email="jaikumaran26@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)
