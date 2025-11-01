from setuptools import setup, find_packages

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

# get version from __version__ variable in project_business_unit/__init__.py
from project_business_unit import __version__ as version

setup(
    name="project_business_unit",
    version=version,
    description="Multi-business unit project management with revenue recognition",
    author="AlSafwan",
    author_email="admin@alsafwan.com",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=install_requires
)
