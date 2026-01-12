"""Setup file for backward compatibility with older pip versions."""

from setuptools import setup

# Read version from package
exec(open("src/caseshift/__init__.py").read())

setup(
    name="caseshift",
    version=__version__,
    description="A fast CLI tool for converting variable names between naming conventions",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="caseshift contributors",
    license="MIT",
    packages=["caseshift"],
    package_dir={"": "src"},
    install_requires=[
        "click>=8.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "mypy>=1.0.0",
            "flake8>=6.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "caseshift=caseshift.cli:main",
        ],
    },
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Text Processing",
        "Topic :: Utilities",
    ],
    keywords="cli converter camelcase snake_case kebab-case naming refactoring",
)
