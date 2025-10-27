# main.py
from vending import VendingMachine

def main():
    machine = VendingMachine()
    print("🎯 به دستگاه فروش خودکار خوش آمدید!")
    print("برای خروج 'q' را وارد کنید.\n")

    while True:
        if machine.is_empty():
            print("🏆 همه کالاها فروخته شدند! شما برنده‌اید!")
            break

        print("\n📦 موجودی فعلی:")
        for name, count in machine.get_stock().items():
            print(f"  - {name}: {count} عدد")

        print(f"\n💰 موجودی فعلی شما: {machine.get_balance():.2f}$")
        print("\nگزینه‌ها:")
        print("1️⃣  وارد کردن پول")
        print("2️⃣  خرید کالا")
        print("3️⃣  خروج")

        choice = input("انتخاب شما: ").strip().lower()

        if choice == "1":
            try:
                amount = float(input("مبلغ را وارد کنید: "))
                machine.insert_money(amount)
            except ValueError:
                print("عدد نامعتبر!")
        elif choice == "2":
            item = input("نام کالا را وارد کنید (Chips یا Soda): ").capitalize()
            machine.select_item(item)
        elif choice == "3" or choice == "q":
            print("👋 خداحافظ! تا دفعه‌ی بعد...")
            break
        else:
            print("❌ انتخاب نامعتبر!")


if __name__ == "__main__":
    main()
