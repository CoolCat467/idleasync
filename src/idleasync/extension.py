"""Asynchronous runtime IDLE Extension."""

# Programmed by CoolCat467

from __future__ import annotations

# IDLE asynchronous runtime integration extension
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

__title__ = "extension"
__author__ = "CoolCat467"
__license__ = "GNU General Public License Version 3"

import contextlib
from functools import wraps
from typing import TYPE_CHECKING, ClassVar

from idleasync import tktrio, utils

if TYPE_CHECKING:
    from collections.abc import Awaitable, Callable
    from idlelib.pyshell import PyShellEditorWindow


class idleasync(utils.BaseExtension):  # noqa: N801
    """Provide functionality to run Trio-flavored async functions."""

    __slots__ = ("ignore_status_names", "triorun")

    # Default values for configuration file
    values: ClassVar[dict[str, str]] = {
        "enable": "True",
        "enable_editor": "True",
        "enable_shell": "True",
    }

    def __init__(self, editwin: PyShellEditorWindow) -> None:
        """Initialize the settings for this extension."""
        super().__init__(editwin)

        self.triorun = tktrio.TkTrioRunner(
            self.editwin.top,
            # self.flist,
            restore_close=self.editwin.close,
        )
        self.ignore_status_names: set[str] = set()

    def add_ignore_task_status_entry(self, task_name: str) -> None:
        """Add an ignore task status name entry."""
        self.ignore_status_names.add(task_name)

    def update_task_status(self, ignore: set[str] | None = None) -> None:
        """Update async task statusbar entry."""
        display = ""
        if hasattr(self.triorun, "nursery"):
            child_tasks = self.triorun.nursery.child_tasks
            task_names = {task.name.rsplit(".", 1)[-1] for task in child_tasks}
            task_names -= self.ignore_status_names
            if ignore:
                task_names -= ignore
            if task_names:
                tasks = (
                    name.removesuffix("_async").removesuffix("_event")
                    for name in sorted(task_names)
                )
                tasks = (" ".join(name.split("_")).title() for name in tasks)
                plural = "s" if len(task_names) > 1 else ""
                display = f"Async task{plural}: {', '.join(tasks)}"
        self.editwin.status_bar.set_label("asyncstatus", display, side="right")

    def run(
        self,
        async_function: Callable[[], Awaitable[None]],
    ) -> None:
        """Run a Trio-flavored async function in the background."""

        @wraps(async_function)
        async def task_status_wrap() -> None:
            self.update_task_status()
            try:
                await async_function()
            finally:
                self.update_task_status({async_function.__name__})

        return self.triorun(task_status_wrap)

    @utils.log_exceptions
    def on_reloading(self) -> None:
        """Handle cleanup before idlereload reloads this extension."""
        with contextlib.suppress(AttributeError):
            if not self.triorun.active:
                self.triorun.uninstall_protocol_override()
                del self.triorun
