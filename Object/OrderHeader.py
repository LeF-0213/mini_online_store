from datetime import datetime

class OrderHeader:
  def __init__(self, id=None, member_id=None, total_price=None, status='ready', created_at=None):
    self.__id = id
    self.__member_id = member_id
    self.__total_price = total_price
    self.__status = status # ENUM 값 중 하나여야 함 ('ready', 'paid', 'shipping', 'done', 'cancel')
    self.__created_at = created_at if created_at else datetime.now()

  def setId(self, id):
    self.__id = id

  def getId(self):
    return self.__id

  def setMemberId(self, member_id):
    self.__member_id = member_id

  def getMemberId(self):
    return self.__member_id

  def setTotalPrice(self, total_price):
    self.__total_price = total_price

  def getTotalPrice(self):
    return self.__total_price

  def setStatus(self, status):
    self.__status = status

  def getStatus(self):
    return self.__status

  def setCreatedAt(self, created_at):
    self.__created_at = created_at

  def getCreatedAt(self):
    return self.__created_at