from typing import Union



def add(a: Union[int | float], b: Union[int | float]) -> int:
    return a + b


def same_namber(list_1: list, list_2: list) -> list:
    return list(set(list_1) & set(list_2))
