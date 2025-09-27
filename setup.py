from setuptools import setup, find_packages

setup(
    name="azure-blob-storage-wrapper",
    version="1.0.0",
    author="imehighlow",
    description="Simple Azure Blob Storage CRUD wrapper",
    long_description="A minimal wrapper for Azure Blob Storage operations with upload, download, list, delete, and exists functionality.",
    long_description_content_type="text/plain",
    url="https://github.com/imehighlow/azure-blob-storage-wrapper",
    packages=find_packages(),
    install_requires=[
        "azure-storage-blob>=12.0.0",
        "azure-identity>=1.0.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: Public Domain",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
)
