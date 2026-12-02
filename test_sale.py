
from models.sale import Sale

data = {
    "id": "1",
    "product": "Laptop",
    "category": "Electronics",
    "quantity": "2",
    "price": "1000.00",
    "status": "completed"
}

sale = Sale(data)

print("Товар:", sale.product)
print("Количество:", sale.quantity)
print("Цена:", sale.price)
print("Попыток создания:", Sale.total_attempts)
print("Успешных созданий:", Sale.successful_creations)
