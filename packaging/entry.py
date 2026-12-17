"""
Entry point used by PyInstaller.

PyInstaller cannot run a module that uses relative imports directly, so this
tiny file uses an absolute import instead.
"""

from qrypta.gui import main

if __name__ == "__main__":
    main()
