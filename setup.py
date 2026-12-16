#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages

requirements = [
    'Jinja2<=3.1.6',
    'jsonschema==4.26.0',
    'requests<=2.34.2',
    'rfc3987<=1.3.8',  # For 'uri' format validation in jsonschema
    'fqdn<=1.6.0',  # For 'hostname' format validation in jsonschema
    'supervisor<=4.3.0',
    'tailer<=0.4.1',
    'PyYAML<=6.0.3',
    'diamond @ git+ssh://git@github.com/hostedgraphite/Diamond.git@v6.0.0',
]

setup(
    name='hg-agent-periodic',
    version='3.0.0',
    description='Periodic tasks script for the Hosted Graphite agent.',
    long_description='Periodic tasks script for the Hosted Graphite agent.',
    author='Metricfire',
    author_email='maintainer@metricfire.com',
    url='https://github.com/metricfire/hg-agent-periodic',
    packages=find_packages(),
    package_data={'hg_agent_periodic': ['templates/*']},
    scripts=[
        'bin/hg-agent-periodic',
        'bin/hg-agent-config',
        'bin/hg-agent-diamond-config',
    ],
    install_requires=requirements,
    python_requires='>=3.12',
    include_package_data=True,
    zip_safe=False,
    keywords='hg-agent-periodic',
    classifiers=[],
)
