import sqlite3

conn = sqlite3.connect('shop.db')
cursor = conn.cursor()

new_products=[
    (4,'薯條',50,'c4.JPG'),
    (5,'薯條',50,'c5.JPG'),
    (6,'薯條',50,'c6.JPG'),
    (7,'薯條',50,'c7.JPG'),
    (8,'薯條',50,'c8.JPG'),
    (9,'薯條',50,'c9.JPG'),
          
    
    ]

#如何一筆一筆寫入資料庫
cursor.executemany('insert into products (id,name,price,image) values (?,?,?,?)',
                   new_products
                   
                  ) 
#更新或寫入或執行
conn.commit()
conn.close()
print('新增產品完成!!!')
