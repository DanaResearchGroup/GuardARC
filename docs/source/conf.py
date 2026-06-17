"""Sphinx configuration for GuardARC docs."""

import os
import sys

sys.path.insert(0, os.path.abspath("../.."))

from guardarc.common import VERSION  # noqa: E402

project = "GuardARC"
copyright = "2026, Dana Research Group, Technion -- Israel Institute of Technology"
author = "Dana Research Group"
release = VERSION
version = VERSION

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
    "sphinx.ext.todo",
    "sphinx.ext.githubpages",
]

templates_path = ["_templates"]
exclude_patterns = []

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]

autodoc_member_order = "bysource"
napoleon_google_docstring = True
napoleon_numpy_docstring = False
todo_include_todos = True

intersphinx_mapping = {"python": ("https://docs.python.org/3", None)}
