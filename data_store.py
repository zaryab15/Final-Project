from typing import List, TypeVar, Generic

T = TypeVar('T')

class DataStore(Generic[T]):
    def __init__(self, prefix: str = 'TKT'):
        self.items: List[T] = []
        self.counter: int = 0
        self.prefix: str = prefix

    def add_item(self, item: T):
        self.items.append(item)

    def get_all_items(self) -> List[T]:
        return self.items

    def get_next_id(self) -> str:
        new_id = f'{self.prefix}-{self.counter + 1}'
        self.counter += 1
        return new_id