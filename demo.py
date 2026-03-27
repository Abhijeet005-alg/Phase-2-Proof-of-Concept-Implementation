from recommendation_system import RecommendationSystem


def run_demo():
    system = RecommendationSystem()

    # Add users
    system.add_user("U1", {"name": "Alice"})
    system.add_user("U2", {"name": "Bob"})

    # Add interactions
    system.add_interaction("U1", "ProductA")
    system.add_interaction("U1", "ProductB")
    system.add_interaction("U2", "ProductA")

    # Add product scores
    system.add_product_score("ProductA", 3)
    system.add_product_score("ProductB", 1)
    system.add_product_score("ProductC", 5)

    # Display system
    system.show_system()


if __name__ == "__main__":
    run_demo()
