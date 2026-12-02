
from models.sale import Sale
from services.analytics import SalesAnalytics

analytics = SalesAnalytics()

sale1 = Sale({
    "id": "1",
    "product": "Laptop",
    "category": "Electronics",
    "quantity": "2",
    "price": "1000",
    "status": "completed"
})

sale2 = Sale({
    "id": "2",
    "product": "Mouse",
    "category": "Electronics",
    "quantity": "5",
    "price": "20",
    "status": "completed"
})

sale3 = Sale({
    "id": "3",
    "product": "Laptop",
    "category": "Electronics",
    "quantity": "1",
    "price": "1000",
    "status": "pending"
})

analytics.add_sale(sale1)
analytics.add_sale(sale2)
analytics.add_sale(sale3)

print("Общая выручка:", analytics.total_revenue)
print("Средний чек:", analytics.get_average_check())
print("Популярный товар:", analytics.get_most_popular_product())
print("Прибыльная категория:", analytics.get_highest_revenue_category())
print("Топ товаров:", analytics.get_top_5_products())
