from setuptools import setup, find_packages

setup(
    name='connect_aws',
    version='1.3',
    packages=find_packages(),
    install_requires=[
        'boto3'
    ]
)
