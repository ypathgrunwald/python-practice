from typing import Callable


class GenericSorter:
    """
    Sorts a list of items, items can have any type
    """
    @staticmethod
    def sort_list(items):
        items.sort()


class CustomList:
    """
    Uses an internal list to hold elements
    Operations: add, get, size, print_all
    Notes:
        elements is the regular instance variable (attribute), public by convention
        _elements is a convention for "internal use. It signals to developers that this is and
            internal private attribute. It matter when your attribute is part of an internal state
            if modifying it could break the class.
        *elements - the "splat" operator. It is a pythong operator that collects arguments into a tuple
        add_all(*elements), calling with add_all(1,2,3)

    TODO why use list(elements), is there better way to use a list in a class?
    TODO difference between list and tuples
    """
    def __init__(self, *elements):
        self._elements = list(elements)

    def add(self, element):
        self._elements.append(element)

    def get(self, index):
        if index < 0 or index >=len(self._elements):
            raise IndexError(f"Index {index} out of bounds")
        return self._elements[index]

    def size(self):
        return len(self._elements)

    def print_all(self):
        #TODO:will print use __repr__?
        print(f"List elements are: {self._elements}")

class Repository:
    """
    Holds a repository of entities in the form of key-value pairs: ID, Entity
    Operations: save, get, find_all, map, repr
    """
    def __init__(self):
        #TODO: why use rep and does {} mean a dictionary
        self._repo = {}

    def save(self, entity_id, entity):
        self._repo[entity_id] = entity

    def get(self, entity_id):
        return self._repo[entity_id]

    def find_all(self):
        return list(self._repo.values())

    #TODO: how does this lambada work, what is callable?
    def map(self, func: Callable):
        return [func(e) for e in self._repo.values()]

    def __repr__(self):
        return repr(self._repo)