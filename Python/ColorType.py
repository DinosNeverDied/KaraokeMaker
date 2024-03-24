from enum import Enum


class ColorType(Enum):
    Undefined = (0,)
    ColorByWord = (1,)
    OverrideColor = (2,)
    Particle = (4,)
    EmptyTranslation = 8

    def __str__(self):
        return self.name

    def __repr__(self) -> str:
        return self.__str__()
