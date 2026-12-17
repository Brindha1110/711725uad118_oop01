
from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    @property
    def seconds(self):
        durations = {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5
        }
        return durations[self]

    def next(self):
        lights = list(Light)
        index = lights.index(self)
        return lights[(index + 1) % len(lights)]


light = Light.RED

for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()
