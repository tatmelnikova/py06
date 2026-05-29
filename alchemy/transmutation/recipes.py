#!/usr/bin/env python3
from ..elements import create_air
from elements import create_fire
from alchemy import potions


def lead_to_gold() -> str:
    return (f"Recipe transmuting Lead to Gold: brew '{create_air()}'" +
            f" and '{potions.strength_potion()}' mixed with '{create_fire()}'")
