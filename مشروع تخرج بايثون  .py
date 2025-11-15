 # -------------الشاشة الاولى--------------
# -------ادخال اسم المستخدم وكلمة السر ----------
def first_screen():
    trix = 0
    max_trix = 3
    true_username = "asd"  # اسم المستخدم الصحيح
    true_password = "123"  # كلمة السر الصحيحة
    while trix < max_trix:
        try:
            print("-----------first screen----------")
            username = input("Please enter your username🧑‍💻: ")  #ادخل اسم المستخدم
            password = input("Please enter your password🔑: ")  #ادخل كلمه السر
            if username == true_username and password == true_password: # اذا صح بنقلك للشاشة الثانيه
                print("welcome ✅")
                break
            else:
                raise ValueError("❌wrong username or password❌")
        except ValueError as e:
            print(e)
            trix += 1
            if trix == max_trix:
                print("you have no attempts left ❌❌❌") # اذا ادخلت المعلومات ثلاث مرات غلط بخرجك من الموقع
                exit()        # خروج من البرنامج
first_screen()
                             #=========second screen=========
                             # =======ادخال بيانات وتخزينها=======
save_data = []  # المخزن الرئيسي
def cc_data():
    print("<<<<<<<<<second screen>>>>>>>>>")
    name = input("enter product name: ")   #اسم المنتج
    number = int(input("enter quantity: "))  # عدد القطع
    date = input("enter date: ")    # تاريخ الادخال
    cost = float(input("enter cost: "))   # تكلفه  المنتج
    place = input("enter place: ")   # المكان

    product = {
        "name": name,
        "number": number,
        "date": date,
        "cost": cost,
        "place": place
    }
    save_data.append(product)    # مشان نحفظ البيانات
    print("👌 product saved in main store")   # مشان نخزن المنتجات في الفرع الفرع الرئيسي


# =========عرض البضائع في المستودع الرئيسي========
def view_data():
    if not save_data:
        print("🤷‍♂️ No products in main store")
        return
    print("\n📦 Products in main store:\n")
    print(save_data)    #عرض منتجات الفرع الرئيسي

# ----------الأفرع -----------
branches = {
    "irbid": [],
    "amman": [],
    "zarqa": []
}
# ======= نقل جزء من المنتج من الفرع الرئيسي لفرع معين =======
def transfer_to_branch(branch_name):
    if not save_data:
        print("❌ No products in main store for transfer")
        return

    print("\n📦 Products in main store:")
    for i, product in enumerate(save_data, start=1):
        print(i, product)

    choice = int(input("اختر رقم المنتج لنقله: ")) - 1    # كل منتج بصير اله رقم
    if 0 <= choice < len(save_data):
        product = save_data[choice]

        print(f"\n🔹 المنتج المختار: {product['name']} | الكمية: {product['number']}")
        qty = int(input("ادخل الكمية المراد نقلها: "))  #مشان ندخل كم عدد القطع الي بدنا نخلهن

        if qty <= 0:
            print("❌ الكمية لازم تكون أكبر من صفر")
            return

        if qty > product["number"]:
            print("❌ الكمية أكبر من الموجود بالمستودع")
            return

                                             # إنشاء نسخة من المنتج بالنقل
        transferred_product = product.copy()
        transferred_product["number"] = qty

                                    # خصم الكمية من الفرع الرئيسي
        product["number"] -= qty

                                                       # إضافة للفرع المختار
        branches[branch_name].append(transferred_product)

        print(f"✅ تم نقل {qty} من المنتج {product['name']} إلى {branch_name}")
        print(f"📦 الكمية المتبقية في المستودع الرئيسي: {product['number']}")

                                   # إذا خلص المنتج من الرئيسي ينشال
        if product["number"] == 0:
            save_data.pop(choice)

    else:
        print("❌ اختيار غير صحيح")


# ========== اختيار الفرع ==========
def choice_branches():
    print("\nالأفرع المتاحة:")
    for i, branch in enumerate(branches.keys(), start=1):
        print(i, branch)
    branch_choice = int(input("اختر رقم الفرع: ")) - 1
    branch_names = list(branches.keys())

    if 0 <= branch_choice < len(branch_names):
        transfer_to_branch(branch_names[branch_choice])
    else:
        print("❌ فرع غير صحيح")


# ==================== عرض محتويات الأفرع ====================
def view_branches():
    for branch, items in branches.items():
        print(f"\n📍 {branch.upper()} branch:")
        if items:
            for i, product in enumerate(items, start=1):
                print(i, product)
        else:
            print("❌ No products")


# ==================== رسم بياني ====================
def plot_ii():
    import matplotlib.pyplot as plt

    if not save_data:
        print("❌ لا يوجد منتجات بالمستودع الرئيسي للرسم")
        return

    x = [p["name"] for p in save_data]  # أسماء المنتجات
    y = [p["number"] for p in save_data]  # الكميات

    plt.bar(x, y, color="green")
    plt.title("Products in main store")
    plt.xlabel("Product name")
    plt.ylabel("Quantity")
    plt.show()

# ==================== رسم بياني للأفرع ====================
def plot_branches():
    import matplotlib.pyplot as plt

    has_data = False
    for branch, items in branches.items():
        if items:
            has_data = True
            break
    if not has_data:
        print("❌ لا يوجد منتجات في أي فرع")
        return

    plt.figure(figsize=(10,6))

    colors = ["red", "blue", "orange", "purple", "brown", "cyan"]
    for idx, (branch, items) in enumerate(branches.items()):
        if not items:
            continue
        x = [p["name"] for p in items]
        y = [p["number"] for p in items]
        plt.bar([f"{branch}-{name}" for name in x], y,
                color=colors[idx % len(colors)], label=branch)

    plt.title("Products in Branches")
    plt.xlabel("Branch - Product")
    plt.ylabel("Quantity")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


# ==================== القائمة الرئيسية ====================
open_screen=True
while open_screen:
    print("""
        1) Input new product in main store
        2) Show products in main store
        3) Transfer product to branch
        4) View branches content
        5) Show plot (main store)
        6) Show plot (branches)
        7) Exit the program
    """)
               #مشان نستعدي الي بدنا اياه متى ما بدنا ونسهل  استدعاء الكود👌👌
    choice=input("Enter your choice: ")
    if choice=="1":
        cc_data()
    elif choice=="2":
        view_data()
    elif choice=="3":
        choice_branches()
    elif choice=="4":
        view_branches()
    elif choice=="5":
        plot_ii()
    elif choice=="6":
        plot_branches()
    elif choice=="7":
        print("Thank you for using this program 😊")
        break
    else:
        print(" ❌ Wrong choice ❌ ")