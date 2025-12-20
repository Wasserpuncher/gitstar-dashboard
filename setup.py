from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="gitstar-dashboard",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Beautiful GitHub Dashboard for Terminal - Visualize your GitHub stats in style",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/gitstar-dashboard",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Version Control :: Git",
        "Topic :: Terminals",
    ],
    python_requires=">=3.8",
    install_requires=[
        "typer[all]>=0.9.0",
        "rich>=13.0.0",
        "requests>=2.28.0",
        "click>=8.0.0",
    ],
    entry_points={
        "console_scripts": [
            "gitstar=gitstar.cli:app",
        ],
    },
    keywords="github analytics dashboard terminal cli",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/gitstar-dashboard/issues",
        "Source": "https://github.com/yourusername/gitstar-dashboard",
    },
)
