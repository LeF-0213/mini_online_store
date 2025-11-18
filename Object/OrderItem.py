class OrderItem:
  def __init__(self, id=None, order_id=None, product_id=None, quantity=None, price=None):
    self.__id = id
    self.__order_id = order_id
    self.__product_id = product_id
    self.__quantity = quantity
    self.__price = price # 주문 시점의 상품 가격

  def setId(self, id):
    self.__id = id

  def getId(self):
    return self.__id

  def setOrderId(self, order_id):
    self.__order_id = order_id

  def getOrderId(self):
    return self.__order_id

  def setProductId(self, product_id):
    self.__product_id = product_id

  def getProductId(self):
    return self.__product_id

  def setQuantity(self, quantity):
    self.__quantity = quantity

  def getQuantity(self):
    return self.__quantity

  def setPrice(self, price):
    self.__price = price

  def getPrice(self):
    return self.__price