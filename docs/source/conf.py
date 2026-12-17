import os
import sys

sys.path.insert(0, os.path.abspath('.'))

# Project information
project = 'Web3 Transfer Agent Depository'
copyright = '2025, BlockTrans Syndicate'
author = 'BlockTransfer'

# Release and version
release = '0.1'
version = '0.1.0'

# Extensions
extensions = [
    'myst_parser',
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx_markdown_tables',
]

# Source suffixes
source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}

# HTML output options
html_theme = 'sphinx_rtd_theme'
html_theme_options = {
    'collapse_navigation': False,
    'display_version': True,
    'navigation_depth': 4,
    'style_nav_header_background': '#AC51FF',
}
html_static_path = ['_static']
html_favicon = '_static/favicon.ico'

# EPUB output options
epub_show_urls = 'footnote'

# Master document
master_doc = 'index'
