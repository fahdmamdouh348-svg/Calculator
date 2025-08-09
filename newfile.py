# آلة حاسبة بسيطة - Python
# تشتغل على Pydroid أو Replit

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None  # إشارة للخطأ: قسمة على صفر
    return a / b

def power(a, b):
    return a ** b

def modulus(a, b):
    return a % b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("دخل غير صالح — رجاءً اكتب رقم صالح.")

def main():
    print("=== آلة حاسبة بسيطة ===")
    while True:
        print("\nاختر عملية:")
        print("1. جمع (+)")
        print("2. طرح (-)")
        print("3. ضرب (*)")
        print("4. قسمة (/)")
        print("5. أس (^)")     # سيتم استخدام power
        print("6. باقي القسمة (%)")
        print("7. خروج")

        choice = input("اختار رقم العملية: ").strip()

        if choice == "7":
            print("باي 👋")
            break

        if choice not in {"1","2","3","4","5","6"}:
            print("اختيار غير صحيح، حاول تاني.")
            continue

        x = get_number("اكتب الرقم الأول: ")
        y = get_number("اكتب الرقم الثاني: ")

        if choice == "1":
            res = add(x, y)
            op = "+"
        elif choice == "2":
            res = subtract(x, y)
            op = "-"
        elif choice == "3":
            res = multiply(x, y)
            op = "*"
        elif choice == "4":
            res = divide(x, y)
            op = "/"
            if res is None:
                print("خطأ: القسمة على صفر غير معرفة.")
                continue
        elif choice == "5":
            res = power(x, y)
            op = "^"
        elif choice == "6":
            # باقي القسمة يشتغل بالأعداد الصحيحة غالبًا،
            # هنحول للأعداد الصحيحة لو هما فعلاً أعداد صحيحة
            try:
                ix = int(x)
                iy = int(y)
                res = modulus(ix, iy)
            except Exception:
                print("لباقي القسمة، ارجوا إدخال أعداد صحيحة (بدون فاصلة).")
                continue
            op = "%"

        print(f"\n{ x } {op} { y } = { res }")

if __name__ == "__main__":
    main()
