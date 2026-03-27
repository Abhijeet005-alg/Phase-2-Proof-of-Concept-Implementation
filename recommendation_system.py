from hash_table import HashTable
from graph import Graph
from bst import BinarySearchTree


class RecommendationSystem:
    """
    Combines all data structures into a working PoC system
    """

    def __init__(self):
        self.users = HashTable()
        self.interactions = Graph()
        self.products = BinarySearchTree()

    def add_user(self, user_id, user_data):
        self.users.insert(user_id, user_data)

    def add_interaction(self, user, product):
        self.interactions.add_edge(user, product)

    def add_product_score(self, product, score):
        self.products.root = self.products.insert(self.products.root, score, product)

    def recommend_products(self):
        """
        Returns ranked products
        """
        return self.products.get_sorted_products()

    def show_system(self):
        print("\n--- Users ---")
        self.users.display()

        print("\n--- Interactions ---")
        self.interactions.display()

        print("\n--- Ranked Products ---")
        print(self.recommend_products())
