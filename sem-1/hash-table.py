class HashTable: 

    def __init__(self, capacity: int = 8) -> None:
        self.capacity = capacity
        self.size = 0
        self.buckets: list[list[tuple[str, object]]] = [[] for _ in range(capacity)]

        def _hash(self, key : str):

            if not isinstance(key , str):
                raise TypeError("La clave debe ser str")
            
            hash_val = 0
            for letter in key:
                hash_val += (hash_val * 31) + ord(letter)

            return hash_val % self.capacity

        

        