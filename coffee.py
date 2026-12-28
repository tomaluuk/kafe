from dataclasses import dataclass
from abc import ABC

class Coffee(ABC):
    name: str

    def prepare(self):
        pass

    def pour_espresso(self, double: bool):
        size = "double" if double else "single"
        
        print(f"Pouring a {size} espresso...")

    def froth_milk(self):
        print("Frothing milk...")

    def pour_milk(self):
        print("Pouring milk...")

    @classmethod
    def from_str(cls, coffee_str: str) -> 'Coffee':
        coffee = COFFEE_MAPPING.get(coffee_str.lower(), None)
        
        if coffee is None:
            raise ValueError(f"Unknown coffee type: {coffee_str}")
        
        return coffee 

    def __str__(self):
        return self.name

    def __repr__(self):
        pass
        

@dataclass
class FlatWhite(Coffee):
    name = "Flat White"
    
    def prepare(self):
        self.pour_espresso(double=True)
        self.froth_milk()
        self.pour_milk()
        print("coffee prepared")

COFFEE_MAPPING = {
    "flat_white": FlatWhite
}
