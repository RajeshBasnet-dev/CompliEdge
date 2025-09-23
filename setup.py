"""
Setup script for CompliEdge Django GRC Management System.
Defines package metadata and dependencies for PyPI publishing.
"""
from setuptools import setup, find_packages

setup(
    name="CompliEdge",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "Django>=4.2.0,<5.0.0",
        "Pillow>=9.0.0",
        "django-crispy-forms>=2.0.0",
        "crispy-tailwind>=0.6.0",
        "pyotp>=2.6.0",
        "qrcode>=7.3.1",
        "python-decouple>=3.6",
        "requests>=2.31.0"
    ],
    description="Enterprise GRC Management System built with Django",
    author="Rajesh Basnet",
    author_email="basnetrajesh245@gmail.com",
    url="https://github.com/RajeshBasnet-dev/CompliEdge",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Framework :: Django",
        "Operating System :: OS Independent",
    ],
)
