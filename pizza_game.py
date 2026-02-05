import time
import random

class PizzaGame:
    def __init__(self):
        self.money = 100
        self.inventory = {"dough": 5, "tomato": 5, "cheese": 5}
        self.pizza_price = 20
        self.ingredient_cost = 5
        self.is_running = True

    def show_status(self):
        print("\n--- PIZZA TYCOON STATUS ---")
        print(f"💰 Money: ${self.money}")
        print(f"📦 Inventory: {self.inventory}")
        print("---------------------------")

    def buy_ingredients(self):
        print("\n🛒 Shop: 1 unit costs $5")
        choice = input("What to buy? (1: Dough, 2: Tomato, 3: Cheese, 4: Cancel): ")
        
        items = {"1": "dough", "2": "tomato", "3": "cheese"}
        if choice in items:
            if self.money >= self.ingredient_cost:
                self.inventory[items[choice]] += 1
                self.money -= self.ingredient_cost
                print(f"✅ Bought 1 {items[choice]}!")
            else:
                print("❌ Not enough money!")

    def bake_pizza(self):
        # Check if we have enough ingredients
        if self.inventory["dough"] > 0 and self.inventory["tomato"] > 0 and self.inventory["cheese"] > 0:
            print("\n👨‍🍳 Baking your pizza...")
            time.sleep(2)  # Simulation of cooking
            
            self.inventory["dough"] -= 1
            self.inventory["tomato"] -= 1
            self.inventory["cheese"] -= 1
            
            tips = random.randint(1, 10)
            total_earned = self.pizza_price + tips
            self.money += total_earned
            
            print(f"🍕 Pizza is ready! You earned ${total_earned} (including ${tips} tips).")
        else:
            print("\n❌ Not enough ingredients! Go to the shop.")

    def run(self):
        print("Welcome to Pizza Tycoon!")
        while self.is_running:
            self.show_status()
            print("What do you want to do?")
            print("1. Bake Pizza")
            print("2. Buy Ingredients")
            print("3. Exit Game")
            
            action = input("Action (1-3): ")
            
            if action == "1":
                self.bake_pizza()
            elif action == "2":
                self.buy_ingredients()
            elif action == "3":
                print(f"Game Over! Final money: ${self.money}")
                self.is_running = False
            else:
                print("Invalid input!")

if __name__ == "__main__":
    game = PizzaGame()
    game.run()
