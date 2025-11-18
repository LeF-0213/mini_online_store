from datetime import datetime

class Payment:
  def __init__(self, id=None, order_id=None, method=None, paid_amount=None, paid_at=None):
    self.__id = id
    self.__order_id = order_id
    self.__method = method
    self.__paid_amount = paid_amount
    self.__paid_at = paid_at if paid_at else datetime.now()

  def setId(self, id):
    self.__id = id

  def getId(self):
    return self.__id

  def setOrderId(self, order_id):
    self.__order_id = order_id
  
  def getOrderId(self):
    return self.__order_id

  def setMethod(self, method):
    self.__method = method

  def getMethod(self):
    return self.__method

  def setPaidAmount(self, paid_amount):
    self.__paid_amount = paid_amount

  def getPaidAmount(self):
    return self.__paid_amount

  def setPaidAt(self, paid_at):
    self.__paid_at = paid_at

  def getPaidAt(self):
    return self.__paid_at