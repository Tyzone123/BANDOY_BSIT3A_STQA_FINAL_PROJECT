import pytest


def case_id(value):
    return pytest.mark.parametrize("_case_id", [pytest.param(value, id=value)])