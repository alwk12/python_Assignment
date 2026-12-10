class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu_items = {}
        self.book_table = []
        self.customer_orders = []

    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price
        print(item, "added to the menu")

    def book_tables(self, table_number, customer_name, time):
        for booking in self.book_table:
            if booking["table"] == table_number and booking["time"] == time:
                print("Table", table_number, "is already booked at", time)
                return
        booking = {"table": table_number, "customer": customer_name, "time": time}
        self.book_table.append(booking)
        print("Table", table_number, "booked for", customer_name)

    def customer_order(self, customer_name, items):
        total = 0
        for item in items:
            if item not in self.menu_items:
                print(item, "is not on the menu, order cancelled")
                return
            total = total + self.menu_items[item]
        order = {"customer": customer_name, "items": items, "total": total}
        self.customer_orders.append(order)
        print("Order taken for", customer_name)

    def print_menu(self):
        print("\n--- Menu for", self.name, "---")
        for item in self.menu_items:
            print(item, "-", self.menu_items[item])

    def print_reservations(self):
        print("\n--- Table Reservations ---")
        if len(self.book_table) == 0:
            print("No reservations yet")
        for booking in self.book_table:
            print("Table", booking["table"], "|", booking["customer"], "|", booking["time"])

    def print_orders(self):
        print("\n--- Customer Orders ---")
        if len(self.customer_orders) == 0:
            print("No orders yet")
        for order in self.customer_orders:
            print(order["customer"], "ordered", ", ".join(order["items"]), "| Total:", order["total"])


if __name__ == "__main__":
    my_restaurant = Restaurant("Mama Rosa's")

    my_restaurant.add_item_to_menu("Pizza", 12.5)
    my_restaurant.add_item_to_menu("Burger", 8.0)
    my_restaurant.add_item_to_menu("Pasta", 10.0)
    my_restaurant.add_item_to_menu("Juice", 3.5)

    my_restaurant.book_tables(1, "Alice", "18:00")
    my_restaurant.book_tables(2, "Brian", "19:30")
    my_restaurant.book_tables(1, "Cynthia", "18:00")

    my_restaurant.customer_order("Alice", ["Pizza", "Juice"])
    my_restaurant.customer_order("Brian", ["Burger", "Pasta", "Juice"])
    my_restaurant.customer_order("Cynthia", ["Steak"])

    my_restaurant.print_menu()
    my_restaurant.print_reservations()
    my_restaurant.print_orders()
