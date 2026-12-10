class Inventory:
    def __init__(self):
        self.items = {}
        self.item_id = ""
        self.item_name = ""
        self.stock_count = 0
        self.price = 0.0

    def add_item(self, item_id, item_name, stock_count, price):
        if item_id in self.items:
            print("Item", item_id, "already exists")
            return
        self.item_id = item_id
        self.item_name = item_name
        self.stock_count = stock_count
        self.price = price
        self.items[item_id] = {
            "item_name": item_name,
            "stock_count": stock_count,
            "price": price
        }
        print(item_name, "added to inventory")

    def update_item(self, item_id, stock_count=None, price=None):
        if item_id not in self.items:
            print("Item", item_id, "not found")
            return
        if stock_count:
            self.items[item_id]["stock_count"] = stock_count
        if price:
            self.items[item_id]["price"] = price
        print("Item", item_id, "updated")

    def check_item_details(self, item_id):
        if item_id not in self.items:
            print("Item", item_id, "not found")
            return
        item = self.items[item_id]
        print("ID:", item_id)
        print("Name:", item["item_name"])
        print("Stock:", item["stock_count"])
        print("Price:", item["price"])


if __name__ == "__main__":
    store = Inventory()

    store.add_item("A1", "Notebook", 50, 2.5)
    store.add_item("A2", "Pen", 200, 0.5)
    store.add_item("A3", "Backpack", 15, 25.0)
    store.add_item("A1", "Stapler", 10, 6.0)

    store.check_item_details("A1")
    store.update_item("A1", stock_count=40)
    store.update_item("A3", price=22.0)
    store.update_item("Z9", stock_count=5)
    store.check_item_details("A1")
    store.check_item_details("A3")
    store.check_item_details("Z9")
