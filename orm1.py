from peewee import *
from datetime import date

db = SqliteDatabase('sales.db')

class BaseModel(Model):
    class Meta:
        database = db

class Sales(BaseModel):
    product_name = CharField(index=True)
    quantity = IntegerField()
    price = FloatField()
    sale_date = DateField(default=date.today())

    @property
    def total_price(self):
        return self.quantity * self.price



def create_tables():
    with db:
        db.create_tables([Sales])


def seed_data():
    if Sales.select().count() == 0:
        Sales.insert_many([
            {"product_name": "Laptop asus rog", "quantity": 5, "price": 150},
            {"product_name": "LaptopMac M4", "quantity": 3, "price": 2000},
            {"product_name": "Mouse", "quantity": 5, "price": 20},
            {"product_name": "samsung s24", "quantity": 7, "price": 1000},
            {"product_name": "iphone 16 pro max", "quantity": 4, "price": 1500},
            {"product_name": "cpu ryzen 5600xt", "quantity": 3, "price": 200},
            {"product_name": "mother board", "quantity": 15, "price": 750},
            {"product_name": "xbox", "quantity": 7, "price": 600},
            {"product_name": "playstation sony", "quantity": 19, "price": 800},
            {"product_name": "surface", "quantity": 19, "price": 1100},
            {"product_name": "starlink", "quantity": 50, "price": 700},
            {"product_name": "msi labtop", "quantity":6, "price": 1650},
        ]).execute()



def sales_report(start_date=None, end_date=None):
    query = Sales.select()

    if start_date:
        query = query.where(Sales.sale_date >= start_date)
    if end_date:
        query = query.where(Sales.sale_date <= end_date)

    report = (
        query
        .select(
            Sales.product_name,
            fn.SUM(Sales.quantity).alias("total_quantity"),
            fn.SUM(Sales.quantity * Sales.price).alias("total_sales"),
            fn.COUNT(Sales.id).alias("orders_count")
        )
        .group_by(Sales.product_name)
        .order_by(fn.SUM(Sales.quantity * Sales.price).desc())
        .dicts()
    )

    name_width = max(len(row['product_name']) for row in report) + 3

    print("\n📊 گزارش فروش محصولات:\n")
    print(f"{'محصول':<{name_width}}{'تعداد':>0}{'سفارش':>10}{'فروش کل':>25}")
    print("-" * (name_width + 39))

    for row in report:
        print(
            f"{row['product_name']:<{name_width}}"
            f"{row['total_quantity']:>8}"
            f"{row['orders_count']:>8}"
            f"{row['total_sales']:>23,.0f}"
        )

def main():
    db.connect()
    create_tables()
    seed_data()
    sales_report()
    db.close()


if __name__ == "__main__":
    main()
