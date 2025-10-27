# vending.py
from abc import ABC, abstractmethod
import random



class Dispenseable(ABC):
    @abstractmethod
    def dispense(self):
        pass



class Snack(Dispenseable):
    def __init__(self, name: str, price: float):
        self._name = name
        self._price = price

    def get_price(self) -> float:
        return self._price

    def get_name(self) -> str:
        return self._name


# -------------------------
# 3. کلاس Chips
# -------------------------
class Chips(Snack):
    def __init__(self):
        super().__init__("Chips", 1.50)

    def dispense(self):
        print("چیپس‌های ترد بیرون می‌ریزند — از طعم نمکی لذت ببرید! نَم نَم!")


# -------------------------
# 4. کلاس Soda
# -------------------------
class Soda(Snack):
    def __init__(self):
        super().__init__("Soda", 2.00)

    def dispense(self):
        print("قوطی نوشابه با صدای قِل‌قِل می‌افتد — آمادهٔ طراوت باشید! بَروبَروپ!")


# -------------------------
# 5. کلاس VendingMachine
# -------------------------
class VendingMachine:
    def __init__(self):
        self._balance = 0.0
        self._stock = {
            "Chips": {"item": Chips(), "count": 5},
            "Soda": {"item": Soda(), "count": 5},
        }

    def insert_money(self, amount: float):
        if amount <= 0:
            print("مقدار نامعتبر است! لطفاً مبلغ مثبت وارد کنید.")
            return
        self._balance += amount
        print(f"💰 مبلغ {amount:.2f}$ اضافه شد. موجودی فعلی: {self._balance:.2f}$")

    def get_balance(self) -> float:
        return self._balance

    def get_stock(self):
        # بازگرداندن نسخه کپی برای حفظ کپسوله‌سازی
        return {k: v["count"] for k, v in self._stock.items()}

    def _update_stock(self, item_name, change=-1):
        if item_name in self._stock:
            self._stock[item_name]["count"] += change

    def select_item(self, item_name: str):
        if item_name not in self._stock:
            print("❌ کالای نامعتبر است.")
            return

        item_data = self._stock[item_name]
        item = item_data["item"]
        price = item.get_price()

        if item_data["count"] <= 0:
            print(f"چی؟ {item_name} تموم شده؟ فاجعه است!")
            return

        # بررسی پول کافی
        if self._balance < price:
            print("💸 موجودی کافی نیست! لطفاً پول بیشتری وارد کنید.")
            return

        # احتمال ۱۰٪ برای گیر کردن و دریافت رایگان
        stuck = random.random() < 0.1

        if stuck:
            print("😅 اوه! کالا گیر کرد ولی رایگان آزاد شد! شانسی بود!")
        else:
            self._balance -= price

        self._update_stock(item_name)
        print("Cha-ching!")
        item.dispense()
        print(f"💵 موجودی باقی‌مانده: {self._balance:.2f}$")

    def is_empty(self) -> bool:
        return all(v["count"] == 0 for v in self._stock.values())
