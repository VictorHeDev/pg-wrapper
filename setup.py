from setuptools import setup, find_packages

setup(
    name="my_library",
    version="0.1.0",
    description="A simple wrapper for PostgreSQL using psycopg2 and psycopg3.",
    author="Your Name",
    author_email="your.email@example.com",
    url="https://github.com/yourusername/my_library",
    packages=find_packages(where='src'),
    package_dir={"": "src"},
    install_requires=[
        "psycopg2",
        "psycopg3",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
)
