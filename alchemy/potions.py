from alchemy.elements import create_air, create_earth
from elements import create_fire, create_water


def healing_potion() -> str:
    earth_element = create_earth()
    air_element = create_air()
    return (f"Healing potion brewed with '{earth_element}'" +
            f" and '{air_element}'")


def strength_potion() -> str:
    fire_element = create_fire()
    water_element = create_water()
    return (f"Strength potion brewed with '{fire_element}' and" +
            f" '{water_element}'")
