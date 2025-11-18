from Object.OrderHeader import OrderHeader
from Object.OrderItem import OrderItem

class OrderDTO:
  @staticmethod
  def to_header_obejct(data: dict) -> OrderHeader:
    if not data:
      return None
            
    return OrderHeader(
      id = data.get('id'),
      member_id = data.get('member_id'),
      total_price = data.get('total_price'),
      status = data.get('status'),
      created_at = data.get('created_at')
    )

  @staticmethod
  def to_header_tuple(header: OrderHeader) -> tuple:
    return (
      header.getMemberId(),
      header.getTotalPrice(),
      header.getStatus()
    )

  @staticmethod
  def to_item_obejct(data: dict) -> OrderItem:
    if not data:
      return None
            
    return OrderItem(
      id = data.get('id'),
      order_id = data.get('order_id'),
      product_id = data.get('product_id'),
      quantity = data.get('quantity'),
      price = data.get('price')
    )

  @staticmethod
  def to_item_tuple(item: OrderItem) -> tuple:
    return (
      item.getOrderId(),
      item.getProductId(),
      item.getQuantity(),
      item.getPrice()
    )