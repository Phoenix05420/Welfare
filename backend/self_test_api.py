"""
DEPRECATED: self_test_api.py has been replaced by the automated pytest suite in backend/tests/.
Run tests via:
    pytest
"""
import sys
import pytest

if __name__ == "__main__":
    print("Running automated pytest suite...")
    sys.exit(pytest.main(["tests"]))
