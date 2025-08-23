from setuptools import find_packages, setup

setup(
    name = 'Generative AI Project',
    version = '0.0.0',
    author = 'Sakshi H N',
    author_email = 'sakshinhoskeri@gmail.com',
    description =  'Generative AI Project chatbot',
    packages = find_packages(where='src'),
    package_dir = {"": "src"},
    install_requires= [
        "openai",
        "python-dotenv"
    ],
    python_requires='>=3.7',

)