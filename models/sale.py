class Sale:
    total_attempts = 0
    successful_creations = 0
    def __init__(self, data):
        Sale.total_attempts += 1
        required_fields = ["id", "product", "category", "quantity", "price", "status"]
        for field in required_fields:
            if not data.get(field):
                raise ValueError(f"Отсутствует обязательное поле: {field}")
        try:
            self.id = int(data["id"])
            self.quantity = int(data["quantity"])
            self.price = float(data["price"])
        except ValueError:
            raise ValueError("Некорректный формат числовых данных")
        self.product = data["product"]
        self.category = data["category"]
        self.status = data["status"]
        if self.quantity <= 0:
            raise ValueError("Количество должно быть больше нуля")
        if self.price <= 0:
            raise ValueError("Цена должна быть больше нуля")
        if self.status not in ["completed", "cancelled", "pending"]:
            raise ValueError("Некорректный статус продажи")
        Sale.successful_creations += 1
