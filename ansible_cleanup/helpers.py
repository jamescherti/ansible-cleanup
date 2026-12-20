#!/usr/bin/env python
#
# Copyright (C) 2009-2026 James Cherti
# URL: https://github.com/jamescherti/ansible-cleanup
#
# This program is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free Software
# Foundation, either version 3 of the License, or (at your option) any later
# version.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE. See the GNU General Public License for more
# details.
#
# You should have received a copy of the GNU General Public License along with
# this program. If not, see <https://www.gnu.org/licenses/>.
#
"""Helpers."""

from __future__ import annotations

import configparser
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import os
    from collections.abc import Iterable


class AnsibleConfig:
    """Parse and read an 'ansible.cfg' file."""

    def __init__(self, file_name: str | os.PathLike[str]) -> None:
        """Parse 'ansible.cfg'."""
        self.file_name = file_name
        self.config_parser = configparser.ConfigParser()
        self.config_parser.read(file_name)

    def get(self, section: str, variable: str) -> str:
        """Return the value of a variable in a section as a string."""
        return str(self.config_parser.get(section, variable))


def existing_file_with_ext(
    base_path: str | os.PathLike[str], list_extensions: Iterable[str]
) -> Path:
    """Return a path of an existing file that ends with one of the extensions provided.

    >>> one_of_ext_exists("file", [".yml", ".yaml"])
    'file.yaml'
    """
    base_path_str = str(base_path)

    for current_extension in list_extensions:
        new_path = Path(f"{base_path_str}{current_extension}")
        if new_path.exists():
            return new_path

    raise FileNotFoundError(
        f"File not found: {base_path_str} (Extensions: {list_extensions})"
    )


def find_yaml_files(path: str | os.PathLike[str]) -> set[Path]:
    """Return the set of YAML files under a path."""
    result = set()
    for file_name in Path(path).glob("**/*"):
        basename = file_name.name.lower()
        if basename.endswith((".yaml", ".yml")):
            result.add(file_name)

    return result
