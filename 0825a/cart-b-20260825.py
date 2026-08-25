import sqlite3
from flask import Flask,request,render_template,session,redirect,url_for
app=Flask(__name__)

#session 一定要有secrect key
app.secret_key='abc123'



@app.route("/")  
def home():
    
    conn=sqlite3.connect('shop.db')  #讀取資料庫來建立購物網站
    conn.row_factory=sqlite3.Row
    
    cursor=conn.cursor()

    cursor.execute('select * from products')
    products=cursor.fetchall()
    conn.close()

    
# 有人貼上這個網址 就執行下面的函數        
    return render_template(        
        'index4.html',products=products       
                
        )
@app.route("/add_cart/<int:product_id>")  
def add_cart(product_id):
    
    #如果購物車還沒存在，建立空的list
    if 'cart' not in session:
        session['cart']=[]
        
    cart=session['cart']  
    #加入產品的id
    cart.append(product_id)
    #更新購物車
    session['cart']=cart
    #更新網頁
    return redirect(url_for('home'))
    
@app.route("/cart")  
def cart():
    
    cart_ids=session.get('cart',[])
    
    conn=sqlite3.connect('shop.db')  #讀取資料庫來建立購物網站
    conn.row_factory=sqlite3.Row
    
    cursor=conn.cursor()

   
    
    #先設定購物車網頁為空
    cart_products=[]
    
    total=0  #######
    for product_id in cart_ids:
        
        cursor.execute('select * from products where id=?',(product_id,))
        
        product=cursor.fetchone()           
        
    
        if product:    #如果有賣這個物品再加
            cart_products.append((product))
            total=total+product['price']    ########
    
    conn.close()


    
        
 
# 有人貼上這個網址 就執行下面的函數        
    return render_template(        
        'cart.html',cart_products=cart_products,
        total=total
                
        )



#偵錯模式先不開
if __name__ == '__main__':
    app.run(debug=True)
