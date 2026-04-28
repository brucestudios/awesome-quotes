from setuptools import setup, find_packages

setup(
    name="awesome-quotes-cli",
    version="0.1.0",
    author="brucestudios",
    description="A CLI tool to fetch random inspirational quotes",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/brucestudios/awesome-quotes",
    packages=find_packages(),
    py_modules=["quote_cli"],
    entry_points={
        "console_scripts": [
            "quote_cli=quote_cli:main",
        ],
    },
    install_requires=[
        "requests>=2.25.1",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)