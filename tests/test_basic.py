
import pytest
from backup_tool.cli import backup_file

import os

def test_backup_creates_file(tmp_path):

    test_file = tmp_path / "test.txt"
    test_file.write_text("Hello World")

    backup_file(str(test_file))

    backup_folder = "./backup"
    backup_files = os.listdir(backup_folder)

    assert len(backup_files) == 1