from db_connector import db_connector
from Object.Payment import Payment
from dto.PaymentDTO import PaymentDTO
import MySQLdb

class PaymentDAO:
  def insert_payment(self, payment: Payment) -> bool:
    db = db_connector.connect()
    if not db: return False

    sql = "INSERT INTO payment (order_id, method, paid_amount) VALUES (%s, %s, %s)"
    data = PaymentDTO.to_tuple(payment)

    cur = db.cursor()
    cur.execute(sql, data)
    db.commit()
    result = cur.rowcount > 0

    cur.close()
    db_connector.close()
    return result