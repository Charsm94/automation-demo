import smtplib
from email.message import EmailMessage
import csv
import os
from dotenv import load_dotenv

load_dotenv()
total = 0
orders = 0 
sales_per_product = {}

with open ("orders.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        quantity = int(row["quantity"])
        price = int(row["price"])
        amount = quantity * price
        product = row["product"]

        total = total + amount
        orders = orders + 1
        if product in sales_per_product:
            sales_per_product[product]= sales_per_product[product] + amount
        else:
            sales_per_product[product] = amount
        print (row["customer"], product, amount)

print("---")
print("Total orders:", orders)
print("Total sales:", total, "pesos")
print("---")
print("Sales per product:")

for product, amount in sales_per_product.items():
    print(product + ":", amount, "pesos")
best_seller = max(sales_per_product, key=sales_per_product.get)
print("Best seller:", best_seller)
with open("report.txt", "w") as out:
    out.write("Sales Report\n")
    out.write(f"Total orders: {orders}\n")
    out.write(f"Total salse: {total} pesos\n")
    out.write("Sales per product:\n")
    for product, amount in sales_per_product.items():
        out.write(f"{product}: {amount} pesos\n")
    out.write(f"Best seller: {best_seller}\n")
print("Done! report.txt created")

msg = EmailMessage()
msg["Subject"] = "Daily Sales Report"
msg["From"] = os.getenv("GMAIL_EMAIL")
msg["To"] = "charsm94@gmail.com"
msg.set_content(f"Total orders: {orders}\nTotal sales: {total} pesos\nBest seller: {best_seller}")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(os.getenv("GMAIL_EMAIL"), os.getenv("GMAIL_APP_PASSWORD"))
    smtp.send_message(msg)

print("Email sent")