from database.db import connect
import secrets
def products():
    with connect() as c: return [dict(x) for x in c.execute("SELECT * FROM products WHERE active=1").fetchall()]
def orders():
    with connect() as c: return [dict(x) for x in c.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()]
def order(customer,phone,address,pid,qty):
    qty=int(qty)
    if qty<1: raise ValueError("Miqdor noto‘g‘ri")
    with connect() as c:
        p=c.execute("SELECT * FROM products WHERE id=? AND active=1",(int(pid),)).fetchone()
        if p is None or p["stock"]<qty: raise ValueError("Omborda yetarli mahsulot yo‘q")
        total=p["price"]*qty; no="KP"+secrets.token_hex(3).upper()
        c.execute("INSERT INTO orders(order_no,customer,phone,address,product_id,quantity,total,advance) VALUES(?,?,?,?,?,?,?,?)",(no,customer,phone,address,pid,qty,total,total/2))
        c.execute("UPDATE products SET stock=stock-? WHERE id=?",(qty,pid))
        return no,total,total/2
def add_product(d):
    with connect() as c:
        c.execute("INSERT INTO products(code,name_uz,name_ru,description_uz,description_ru,price,stock,image_url) VALUES(?,?,?,?,?,?,?,?)",
        (d["code"],d["name_uz"],d["name_ru"],d["description_uz"],d["description_ru"],float(d["price"]),int(d["stock"]),d["image_url"]))
