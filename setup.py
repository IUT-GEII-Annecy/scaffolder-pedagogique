from setuptools import setup, find_packages

setup(
    name="scaffolder-pedagogique",
    version="2.0.0",
    description="Générateur de structure LaTeX pour supports pédagogiques",
    author="Projet supports_latex",
    python_requires=">=3.8",
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'scaffolder=scaffolder.cli:main',
        ],
    },
    install_requires=[
        # Aucune dépendance externe - stdlib seulement
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
