from setuptools import setup, find_packages

setup(
    name="phoneinfojerk",
    version="0.1.0",
    description="Ethical phone intelligence (offline-first) using phonenumbers",
    packages=find_packages(),
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "phoneinfojerk=phoneinfojerk.cli:main",
        ],
    },
    install_requires=[
        "phonenumbers>=8.12.60",
        "python-dotenv>=1.0.0",
        "requests>=2.28.0",
    ],
    python_requires=">=3.8",
)
