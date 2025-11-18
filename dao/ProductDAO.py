from db_connector import db_connector
from Object.Product import Product
from dto.ProductDTO import ProductDTO
import MySQLdb

class ProductDAO:
  def select_all_products(self) -> list[Product]:
    db = db_connector.connect()
    if not db: return []

    sql = "SELECT * FROM product ORDER BY id"

    cur = db.cursor(MySQLdb.cursors.DictCursor)
    cur.execute(sql)
    rows = cur.fetchall()

    result = [ProductDTO.to_object(row) for row in rows]

    cur.close()
    db_connector.close()
    return result

  def select_product_by_id(self, product_id: int) -> Product:
    db = db_connector.connect()
    if not db: return None

    sql = "SELECT * FROM product WHERE id=%s"
    data = (product_id,)

    cur = db.cursor(MySQLdb.cursors.DictCursor)
    cur.execute(sql, data)
    row = cur.fetchone()

    result = ProductDTO.to_object(row)

    cur.close()
    db_connector.close()
    return result

  def search_products_by_name(self, keyword: str) -> list[Product]:
    db = db_connector.connect()
    if not db: return []

    sql = "SELECT * FROM product WHERE name LIKE %s ORDER BY id"
    data = (f"%{keyword}%",)

    cur = db.cursor(MySQLdb.cursors.DictCursor)
    cur.execute(sql, data)
    rows = cur.fetchall()

    result = [ProductDTO.to_object(row) for row in rows]

    cur.close()
    db_connector.close()
    return result

  # 주문 생성 및 재고 차감 작업 -> 트랜잭션으로 수행
  def update_stock(self, product_id: int, quantity: int, db_conn=None) -> bool:
    db = db_conn if db_conn else db_connector.connect()
    if not db: return False

    sql = "UPDATE product SET stock = stock - %s WHERE id = %s AND stock >= %s"
    data = (quantity, product_id, quantity)

    cur = db.cursor()
    cur.execute(sql, data)

    if db_conn is None:
      db.commit()
    result = cur.rowcount > 0
    
    cur.close()
    if db_conn is None:
      db_connector.close()

    return result
