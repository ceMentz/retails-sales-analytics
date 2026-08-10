import pandas as pd
from faker import Faker
import random
from pathlib import Path

fake = Faker()

random.seed(42)
Faker.seed(42)

# Sukuriame data aplanką jei jo nėra
Path("data").mkdir(exist_ok=True)

catalog = {

    "Laptops": {"brands":["Dell","HP","Lenovo","Apple","Asus"],"subs":["Business","Gaming","Ultrabook"]},
    "Monitors":{"brands":["Samsung","LG","Dell","AOC"],"subs":["24 inch","27 inch","Curved"]},
    "Keyboards":{"brands":["Logitech","Keychron","Razer"],"subs":["Mechanical","Wireless","Office"]},
    "Mice":{"brands":["Logitech","Razer","SteelSeries"],"subs":["Gaming","Wireless","Office"]},
    "Headphones":{"brands":["Sony","JBL","Logitech"],"subs":["Gaming","Wireless","Studio"]},
    "Smartphones":{"brands":["Apple","Samsung","Google"],"subs":["Flagship","Budget","Mid-range"]},
    "Tablets":{"brands":["Apple","Samsung","Lenovo"],"subs":["Mini","Standard","Pro"]},
    "Gaming":{"brands":["Razer","Corsair","Logitech"],"subs":["Accessories","Controllers","Chairs"]},
    "Office":{"brands":["HP","Canon","Brother"],"subs":["Printer","Scanner","Equipment"]},
    "Networking":{"brands":["TP-Link","Cisco","Asus"],"subs":["Router","Switch","WiFi Extender"]},
    "Storage":{"brands":["Samsung","Kingston","Seagate"],"subs":["SSD","HDD","USB"]},
    "Accessories":{"brands":["Anker","Belkin","Baseus"],"subs":["Cable","Adapter","Charger"]},
}

price_ranges = {

    "Laptops": (700,2200),
    "Monitors": (150,900),
    "Keyboards": (25,250),
    "Mice": (15,120),
    "Headphones": (40,500),
    "Smartphones": (250,1600),
    "Tablets": (200,1400),
    "Gaming": (80,600),
    "Office": (50,900),
    "Networking": (40,700),
    "Storage": (20,400),
    "Accessories": (10,100)

}

stock_ranges = {

    "Laptops": (5,30),
    "Monitors": (10,50),
    "Keyboards": (30,150),
    "Mice": (40,200),
    "Headphones": (20,120),
    "Smartphones": (10,60),
    "Tablets": (10,40),
    "Gaming": (10,80),
    "Office": (20,100),
    "Networking": (15,70),
    "Storage": (50,250),
    "Accessories": (100,500)

}

def generate_categories():

    df = pd.DataFrame({

        "category_id": range(1,13),

        "category_name": list(catalog.keys())

    })

    df.to_csv("data/categories.csv",index=False)

    print(f"✓ Categories ({len(df)})")

def generate_stores():

    stores = []

    cities = [

        ("Vilnius","Lithuania"),
        ("Kaunas","Lithuania"),
        ("Klaipėda","Lithuania"),
        ("Riga","Latvia"),
        ("Tallinn","Estonia")

    ]

    for i in range(1,21):

        city,country = random.choice(cities)

        stores.append({

            "store_id": i,

            "store_name": f"{city} Store {i}",

            "city": city,

            "country": country,

            "opening_date": fake.date_between(
                start_date="-5y",
                end_date="-1y"
            )

        })

    df = pd.DataFrame(stores)

    df.to_csv("data/stores.csv",index=False)

    print(f"✓ Stores ({len(df)})")

def generate_products():

    products = []

    categories = list(catalog.keys())

    for i in range(1,301):

        category = random.choice(categories)

        category_id = categories.index(category)+1

        brand = random.choice(
            catalog[category]["brands"]
        )

        subs = random.choice(
            catalog[category]["subs"]
        )

        min_price,max_price = price_ranges[category]

        selling_price = round(
            random.uniform(min_price,max_price),
            2
        )

        cost_price = round(
            selling_price * random.uniform(0.60,0.85),
            2
        )

        min_stock,max_stock = stock_ranges[category]

        stock = random.randint(
            min_stock,
            max_stock
        )

        products.append({

            "product_id": i,

            "category_id": category_id,

            "subcategory": subs,

            "product_name": f"{brand} {subs}",

            "brand": brand,

            "cost_price": cost_price,

            "selling_price": selling_price,

            "stock_quantity": stock

        })

    df = pd.DataFrame(products)

    df.to_csv("data/products.csv",index=False)

    print(f"✓ Products ({len(df)})")

def generate_sales_reps():

    sales_reps = []

    rep_id = 1

    # Kiekviena parduotuvė turės 4–6 darbuotojus
    for store_id in range(1, 21):

        employee_count = random.randint(4, 6)

        for _ in range(employee_count):

            sales_reps.append({

                "sales_rep_id": rep_id,

                "first_name": fake.first_name(),

                "last_name": fake.last_name(),

                "store_id": store_id

            })

            rep_id += 1

    df = pd.DataFrame(sales_reps)

    df.to_csv("data/sales_reps.csv", index=False)

    print(f"✓ Sales Reps ({len(df)})")

def generate_customers():

    customers = []

    cities = [

        ("Vilnius", "Lithuania"),
        ("Kaunas", "Lithuania"),
        ("Klaipėda", "Lithuania"),
        ("Riga", "Latvia"),
        ("Tallinn", "Estonia")

    ]

    for customer_id in range(1, 5001):

        city, country = random.choice(cities)

        customers.append({

            "customer_id": customer_id,

            "first_name": fake.first_name(),

            "last_name": fake.last_name(),

            "email": fake.unique.email(),

            "city": city,

            "country": country,

            "registration_date": fake.date_between(
                start_date="-5y",
                end_date="-30d"
            )

        })

    df = pd.DataFrame(customers)

    df.to_csv("data/customers.csv", index=False)

    print(f"✓ Customers ({len(df)})")

def generate_orders():

    orders = []

    customers = pd.read_csv("data/customers.csv")
    sales_reps = pd.read_csv("data/sales_reps.csv")

    payment_methods = [
        "Cash",
        "Card",
        "Online"
    ]

    # Kiekvienam klientui priskiriame mėgstamą parduotuvę
    favorite_store = {
        customer_id: random.randint(1, 20)
        for customer_id in customers["customer_id"]
    }

    for order_id in range(1, 50001):

        customer = customers.sample(1).iloc[0]

        customer_id = int(customer["customer_id"])

        registration_date = pd.to_datetime(
            customer["registration_date"]
        )

        # 80 % užsakymų vyksta mėgstamoje parduotuvėje
        if random.random() < 0.8:
            store_id = favorite_store[customer_id]
        else:
            store_id = random.randint(1, 20)

        # Darbuotojas tik iš tos parduotuvės
        available_reps = sales_reps[
            sales_reps["store_id"] == store_id
        ]

        sales_rep = available_reps.sample(1).iloc[0]

        # Užsakymas negali būti anksčiau registracijos
        order_date = fake.date_between(
            start_date=registration_date.date(),
            end_date="today"
        )

        orders.append({

            "order_id": order_id,

            "customer_id": customer_id,

            "store_id": store_id,

            "sales_rep_id": int(
                sales_rep["sales_rep_id"]
            ),

            "order_date": order_date,

            "payment_method": random.choice(
                payment_methods
            )

        })

    df = pd.DataFrame(orders)

    df.to_csv("data/orders.csv", index=False)

    print(f"✓ Orders ({len(df)})")

def generate_order_items():

    order_items = []

    item_id = 1

    products = pd.read_csv("data/products.csv")

    # Produktų svoriai apskaičiuojami tik vieną kartą
    weights = []

    for _, row in products.iterrows():

        category = row["category_id"]

        if category == 12:          # Accessories
            weights.append(30)

        elif category in [3, 4]:    # Keyboards, Mice
            weights.append(20)

        elif category == 1:         # Laptops
            weights.append(5)

        else:
            weights.append(10)

    for order_id in range(1, 50001):

        used_products = set()

        items_per_order = random.randint(1, 5)

        for _ in range(items_per_order):

            while True:

                product = products.sample(
                    n=1,
                    weights=weights
                ).iloc[0]

                if product["product_id"] not in used_products:
                    used_products.add(product["product_id"])
                    break

            order_items.append({

                "order_item_id": item_id,

                "order_id": order_id,

                "product_id": int(
                    product["product_id"]
                ),

                "quantity": random.randint(1, 4),

                "unit_price": float(
                    product["selling_price"]
                )

            })

            item_id += 1

    df = pd.DataFrame(order_items)

    df.to_csv("data/order_items.csv", index=False)

    print(f"✓ Order Items ({len(df)})")

if __name__ == "__main__":

    generate_categories()

    generate_stores()

    generate_products()

    generate_sales_reps()

    generate_customers()

    generate_orders()

    generate_order_items()