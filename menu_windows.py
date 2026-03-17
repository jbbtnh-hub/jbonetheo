"""Simple Tkinter example that demonstrates a Windows-style menu bar.

The script is intentionally tiny so it can be run on a fresh Windows
installation without additional dependencies.  The menu is functional –
selecting menu entries updates the status bar or triggers a dialog – so it can
serve as a starting point for experimentation or tutorials.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox
from typing import Callable


class StatusBar(tk.Frame):
    """Tiny status bar that mimics the classic Windows look."""

    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master, relief=tk.SUNKEN, bd=1)
        self._label = tk.Label(self, anchor=tk.W, padx=4)
        self._label.pack(fill=tk.X)

    def set_message(self, message: str) -> None:
        self._label.config(text=message)


class WindowsMenuDemo(tk.Tk):
    """Top-level application window with a Windows-style menu bar."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Windows Menu Demo")
        self.geometry("480x320")
        self.minsize(320, 200)

        self.status_bar = StatusBar(self)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        self._create_menu()
        self._create_body()

    def _create_menu(self) -> None:
        menu_bar = tk.Menu(self)

        file_menu = tk.Menu(menu_bar, tearoff=False)
        self._add_command(file_menu, "New", lambda: self._update_status("Create a new document"))
        self._add_command(file_menu, "Open…", lambda: self._update_status("Open an existing document"))
        self._add_command(file_menu, "Save", lambda: self._update_status("Save the current document"))
        file_menu.add_separator()
        self._add_command(file_menu, "Exit", self.destroy)
        menu_bar.add_cascade(label="File", menu=file_menu)

        edit_menu = tk.Menu(menu_bar, tearoff=False)
        self._add_command(edit_menu, "Cut", lambda: self._update_status("Cut selection to clipboard"))
        self._add_command(edit_menu, "Copy", lambda: self._update_status("Copy selection to clipboard"))
        self._add_command(edit_menu, "Paste", lambda: self._update_status("Paste from clipboard"))
        menu_bar.add_cascade(label="Edit", menu=edit_menu)

        help_menu = tk.Menu(menu_bar, tearoff=False)
        self._add_command(help_menu, "About", self._show_about_dialog)
        menu_bar.add_cascade(label="Help", menu=help_menu)

        self.config(menu=menu_bar)

    def _create_body(self) -> None:
        description = tk.Label(
            self,
            text=(
                "This demo creates a native menu bar using Tkinter.\n"
                "Run it on Windows to see standard accelerators, focus\n"
                "handling, and status updates just like in classic desktop apps."
            ),
            justify=tk.LEFT,
            padx=16,
            pady=16,
        )
        description.pack(expand=True, fill=tk.BOTH)

    def _add_command(self, menu: tk.Menu, label: str, command: Callable[[], None]) -> None:
        menu.add_command(label=label, command=command)

    def _update_status(self, message: str) -> None:
        self.status_bar.set_message(message)

    def _show_about_dialog(self) -> None:
        messagebox.showinfo("About Windows Menu Demo", "This example shows how to build a menu bar in Tkinter.")


def main() -> None:
    WindowsMenuDemo().mainloop()


if __name__ == "__main__":
    main()
