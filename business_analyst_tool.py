# file: business_analyst_tool.py
import streamlit as st
import json

# ==========================================
# البيانات الأساسية
# ==========================================
customers = []

# تحميل البيانات من ملف JSON
def load_data(filename="customers.json"):
    global customers
    try:
        with open(filename, "r", encoding="utf-8") as f:
            customers = json.load(f)
    except FileNotFoundError:
        customers = []

# حفظ البيانات في ملف JSON
def save_data(filename="customers.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(customers, f, ensure_ascii=False, indent=4)

# ==========================================
# الوظائف الأساسية
# ==========================================
def add_customer(name, email, phone):
    customer = {
        "name_customer": name,
        "email_customer": email,
        "phone_number": phone,
        "sales": []
    }
    customers.append(customer)
    save_data()
    st.success("تم إضافة العميل بنجاح ✅")

def add_sale_to_customer(name, product, quantity, price):
    found = False
    for customer in customers:
        if customer["name_customer"].lower() == name.lower():
            sale = {
                "name_product": product,
                "quantity": quantity,
                "price": price,
                "total": quantity * price
            }
            customer["sales"].append(sale)
            found = True
            save_data()
            st.success("تم إضافة المبيعات ✅")
            break
    if not found:
        st.error("العميل غير موجود 😕")

def show_customers():
    if len(customers) == 0:
        st.info("مفيش عملاء مسجلين 😔")
    else:
        for c in customers:
            st.write(f"**اسم العميل:** {c['name_customer']}")
            st.write(f"**البريد الإلكتروني:** {c['email_customer']}")
            st.write(f"**رقم الهاتف:** {c['phone_number']}")
            if len(c["sales"]) == 0:
                st.write("لا توجد مبيعات بعد")
            else:
                st.write("**المبيعات:**")
                for s in c["sales"]:
                    st.write(f"- {s['name_product']} | الكمية: {s['quantity']} | السعر: {s['price']} | الإجمالي: {s['total']}")
            st.write("---")

def search_customer(name):
    found = False
    for c in customers:
        if c["name_customer"].lower() == name.lower():
            st.write(f"**اسم العميل:** {c['name_customer']}")
            st.write(f"**البريد الإلكتروني:** {c['email_customer']}")
            st.write(f"**رقم الهاتف:** {c['phone_number']}")
            if len(c["sales"]) == 0:
                st.write("لا توجد مبيعات بعد")
            else:
                st.write("**المبيعات:**")
                for s in c["sales"]:
                    st.write(f"- {s['name_product']} | الكمية: {s['quantity']} | السعر: {s['price']} | الإجمالي: {s['total']}")
            found = True
    if not found:
        st.error("العميل غير موجود 😕")

def modify_customer(old_name, new_name, new_email, new_phone):
    found = False
    for c in customers:
        if c["name_customer"].lower() == old_name.lower():
            c["name_customer"] = new_name
            c["email_customer"] = new_email
            c["phone_number"] = new_phone
            found = True
            save_data()
            st.success("تم تعديل بيانات العميل ✅")
    if not found:
        st.error("العميل غير موجود 😕")

def delete_customer(name):
    found = False
    for c in customers:
        if c["name_customer"].lower() == name.lower():
            customers.remove(c)
            found = True
            save_data()
            st.success("تم حذف العميل ✅")
            break
    if not found:
        st.error("العميل غير موجود 😕")

# ==========================================
# واجهة Streamlit
# ==========================================
st.title("أداة محلل الأعمال")

# تحميل البيانات عند البداية
load_data()

menu = ["إضافة عميل", "إضافة مبيعات", "عرض العملاء", "بحث عن عميل", "تعديل بيانات عميل", "حذف عميل"]
choice = st.sidebar.selectbox("القائمة", menu)

if choice == "إضافة عميل":
    st.subheader("إضافة عميل جديد")
    name = st.text_input("اسم العميل")
    email = st.text_input("البريد الإلكتروني")
    phone = st.text_input("رقم الهاتف")
    if st.button("إضافة العميل"):
        if name and email and phone:
            add_customer(name, email, phone)
        else:
            st.error("يرجى ملء جميع البيانات")

elif choice == "إضافة مبيعات":
    st.subheader("إضافة مبيعات لعميل")
    name = st.text_input("اسم العميل")
    product = st.text_input("اسم المنتج")
    quantity = st.number_input("الكمية", min_value=1)
    price = st.number_input("السعر", min_value=0.0)
    if st.button("إضافة المبيعات"):
        if name and product and quantity and price:
            add_sale_to_customer(name, product, quantity, price)
        else:
            st.error("يرجى ملء جميع البيانات")

elif choice == "عرض العملاء":
    st.subheader("عرض كل العملاء والمبيعات")
    show_customers()

elif choice == "بحث عن عميل":
    st.subheader("بحث عن عميل")
    name = st.text_input("اسم العميل للبحث")
    if st.button("بحث"):
        if name:
            search_customer(name)
        else:
            st.error("اكتب اسم العميل")

elif choice == "تعديل بيانات عميل":
    st.subheader("تعديل بيانات العميل")
    old_name = st.text_input("اسم العميل الحالي")
    new_name = st.text_input("الاسم الجديد")
    new_email = st.text_input("الإيميل الجديد")
    new_phone = st.text_input("رقم الهاتف الجديد")
    if st.button("تعديل"):
        if old_name and new_name and new_email and new_phone:
            modify_customer(old_name, new_name, new_email, new_phone)
        else:
            st.error("يرجى ملء جميع البيانات")

elif choice == "حذف عميل":
    st.subheader("حذف عميل")
    name = st.text_input("اسم العميل للحذف")
    if st.button("حذف"):
        if name:
            delete_customer(name)
        else:
            st.error("اكتب اسم العميل")
