"""Idle Async - IDLE extension that adds asynchronous code support."""

# Programmed by CoolCat467

from __future__ import annotations

# Copyright (C) 2026  CoolCat467
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

__title__ = "idleasync"
__author__ = "CoolCat467"
__license__ = "GNU General Public License Version 3"
__version__ = "0.0.0"


import argparse
import sys

from idleasync import utils
from idleasync.extension import idleasync as idleasync


def check_installed() -> bool:
    """Make sure extension installed. Return True if installed correctly.

    False indicates the extension was not installed and that the
    configuration file may have been modified to install it.
    """
    try:
        from idleuserextend import check_installed as check_extend_installed
    except ImportError:
        extend_installed = True
    else:
        print("[idleuserextend] ", end="")
        extend_installed = check_extend_installed()

    installed = utils.check_installed(__title__, __version__, idleasync)
    return extend_installed and installed


def run(args: list[str]) -> int:
    """Entry point."""
    parser = argparse.ArgumentParser(
        prog=__title__,
        description="Asynchronous IDLE Integration Extension.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"{__title__} v{__version__}",
    )

    parser.parse_args(args)

    if check_installed():
        return 0
    return 1


def cli_run() -> None:
    """Command line interface entry point."""
    sys.exit(run(sys.argv[1:]))


utils.set_title(__title__)
idleasync.reload()


if __name__ == "__main__":
    print(f"{__title__} v{__version__}\nProgrammed by {__author__}.\n")
    cli_run()
