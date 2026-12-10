from itertools import product

from flask import Flask, render_template, redirect, request
import sqlite3

app = Flask(__name__)

# product
# create
# update
# delete
# get (filter by id, price, name)

@app.get("/")
def index():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM product")
    products = cursor.fetchall()
    conn.close()
    return render_template("index.html",products=products)

@app.post("/create-product")
def createProduct():
    form = request.form
    product_name = form.get("name")
    product_cost = form.get("cost")
    product_price = form.get("price")
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO product (name,cost,price) VALUES (?,?,?)",(product_name,product_cost,product_price))
    conn.commit()
    conn.close()
    return redirect("/")


@app.get("/add")
def add():
    return render_template("add.html")

@app.get("/edit")
def edit():
    return render_template("edit.html")

@app.get("/confirm-delete/<int:product_id>")
def confirm_delete(product_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM product WHERE id = ?", (product_id,))
    product = cursor.fetchone()
    conn.close()
    return render_template("confirm_delete.html", product=product)

@app.post("/delete-product")
def deleteProduct():
    form = request.form
    product_id = form.get("product_id")
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM product WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()
    return redirect("/")

@app.get("/get-update/<int:product_id>")
def getUpdate(product_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM product WHERE id = ?", (product_id,))
    product = cursor.fetchone()
    conn.close()
    return render_template("edit.html", product=product)

@app.post("/do-update")
def doUpdate():
    form = request.form
    product_id = form.get("product_id")
    product_name = form.get("name")
    product_cost = form.get("cost")
    product_price = form.get("price")
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE product SET name = ?, cost = ?, price = ? WHERE id = ?",(product_name,product_cost,product_price,product_id))
    conn.commit()
    conn.close()
    return redirect("/")
