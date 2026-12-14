"""Root pytest setup. `pytest labs projects --solution` tests the reference solutions."""
import os


def pytest_addoption(parser):
    parser.addoption("--solution", action="store_true",
                     help="test the reference solutions instead of your own files")


def pytest_configure(config):
    if config.getoption("solution"):
        os.environ["BOOK_SOLUTION"] = "1"
