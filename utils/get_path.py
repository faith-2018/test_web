import os

import pytest


def get_par_path():
    root_path = os.path.abspath(os.path.dirname(__file__)).split('utils')[0]
    print(root_path)
    return root_path


if __name__ == '__main__':
    pytest.main(get_par_path())