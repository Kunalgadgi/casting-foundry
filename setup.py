from setuptools import setup, find_packages

setup(
	name='casting-foundry',
	version='0.0.1',
	description='Foundry Management Module for ERPNext',
	author='Kunalgadgi',
	author_email='gadgikunal202@gmail.com',
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=[
		'frappe>=13.0.0',
	]
)
