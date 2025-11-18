from dao.OrderDAO import OrderDAO
from dao.ProductDAO import ProductDAO
from dao.PaymentDAO import PaymentDAO
from Object.OrderHeader import OrderHeader
from Object.OrderItem import OrderItem
from Object.Payment import Payment
from typing import List, Tuple

class OrderService:
  def __init__(self):
    self.OrderDAO = OrderDAO()
    self.ProductDAO = ProductDAO()
    self.PaymentDAO = PaymentDAO()

  def create_order_and_pay(self, member_id: int, items_data: List[Tuple[int, int]]) -> int:
    order_items = []
    total_price = 0

    for product_id, quantity in items_data:
      product = self.ProductDAO.select_product_by_id(product_id)

      if product is None or product.getStock() < quantity:
        print(f"상품 ID {product_id}의 재고가 부족하거나 존재하지 않습니다.")
        return 0

      item_price = product.getPrice()
      order_items.append(
        OrderItem(
          product_id = product_id,
          quantity = quantity,
          price = item_price
        )
      )
      total_price += item_price * quantity

    if not order_items:
      return 0

    header = OrderHeader(
      member_id = member_id,
      total_price = total_price,
      status = 'ready'
    )

    order_id = self.OrderDAO.insert_order(header, order_items)

    if order_id:
      payment = Payment(
        order_id = order_id,
        method = "Card",
        paid_amount = total_price
      )

      if self.PaymentDAO.insert_payment(payment):
        self.OrderDAO.update_order_status(order_id, 'PAID')
        return order_id
      else:
        self.OrderDAO.update_order_status(order_id, 'CANCELED')
        print("결제 정보 저장 실패로 주문을 취소합니다.")
        return 0

    else:
      print("트랜잭션 실패로 주문이 롤백되었습니다.")
      return 0

  def get_member_orders(self, member_id: int) -> List[OrderHeader]:
    return self.OrderDAO.select_orders_by_member_id(member_id)

  def get_order_details(self, order_id: int) -> List[OrderItem]:
    return self.OrderDAO.select_order_detail(order_id)