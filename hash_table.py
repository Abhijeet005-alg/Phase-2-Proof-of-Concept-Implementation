class HashTable:
    """
    Hash Table implementation for storing user/product data
    """
    def __init__(self):
        self.table = {}

    def insert(self, key, value):
        """Insert key-value pair"""
        self.table[key] = value

    def get(self, key):
        """Retrieve value by key"""
        return self.table.get(key, "Not Found")

    def delete(self, key):
        """Delete a key"""
        if key in self.table:
            del self.table[key]
            return True
        return False

    def display(self):
        """Display all data"""
        for key, value in self.table.items():
            print(f"{key} -> {value}")
