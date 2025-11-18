from db_connector import db_connector
from Object.OrderHeader import OrderHeader
from Object.OrderItem import OrderItem
from dto.OrderDTO import OrderDTO
from .ProductDAO import ProductDAO
import MySQLdb

class OrderDAO:
  def __init__(self):
    self.ProductDAO = ProductDAO()

  # 주문 생성 및 재고 차감 작업 -> 트랜잭션으로 수행
  def insert_order(self, header: OrderHeader, items: list[OrderItem]) -> int:
    db = db_connector.connect()
    if not db: return 0

    db.autocommit(False)
    order_id = 0

    try:
      header_sql = "INSERT INTO order_header(member_id, total_price, status) VALUES (%s, %s, %s)"
      header_data = OrderDTO.to_header_tuple(header)

      cur = db.cursor()
      cur.execute(header_sql, header_data)
      order_id = cur.lastrowid
      cur.close()

      if order_id:
        item_sql = "INSERT INTO order_item (order_id, product_id, quantity, price) VALUES (%s, %s, %s, %s)"

        cur = db.cursor()
        for item in items:
          item.setOrderId(order_id)
          item_data = OrderDTO.to_item_tuple(item)
          cur.execute(item_sql, item_data)

          if not self.ProductDAO.update_stock(item.getProductId(), item.getQuantity(), db_conn=db):
            raise Exception(e)

        cur.close()
        db.commit()
        return order_id

    except Exception as e:
      if db:
        db.rollback()
        print(f"[오류] 주문 생성 실패: {e}")
      return 0
    finally:
      if db:
        db.autocommit(True)
        db_connector.close()

  def select_orders_by_member_id(self, member_id: int) -> list[OrderHeader]:
    db = db_connector.connect()
    if not db: return []

    sql = "SELECT * FROM order_header WHERE member_id = %s ORDER BY created_at DESC"
    data = (member_id,)

    cur = db.cursor(MySQLdb.cursors.DictCursor)
    cur.execute(sql, data)
    rows = cur.fetchall()

    result = [OrderDTO.to_header_obejct(row) for row in rows]

    cur.close()
    db_connector.close()
    return result

  def select_order_detail(self, order_id: int) -> list[OrderItem]:
    db = db_connector.connect()
    if not db: return []

    sql = "SELECT * FROM order_item WHERE order_id=%s"
    data = (order_id,)

    cur = db.cursor(MySQLdb.cursors.DictCursor)
    cur.execute(sql, data)
    rows = cur.fetchall()

    return [OrderDTO.to_item_obejct(row) for row in rows]

    cur.close()
    db_connector.close()

  def update_order_status(self, order_id: int, status: str) -> bool:
    db = db_connector.connect()
    if not db: return False

    sql = "UPDATE order_header SET status = %s WHERE id = %s"
    data = (status, order_id)

    cur = db.cursor()
    cur.execute(sql, data)
    db.commit()
    result = cur.rowcount > 0

    cur.close()
    db_connector.close()
    return result