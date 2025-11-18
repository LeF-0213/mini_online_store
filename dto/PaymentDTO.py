from Object.Payment import Payment

class PaymentDTO:
  @staticmethod
  def to_object(data: dict) -> Payment:
    if not data:
      return None
      
    return Payment(
      id = data.get('id'),
      order_id = data.get('order_id'),
      method = data.get('method'),
      paid_amount = data.get('paid_amount'),
      paid_at = data.get('paid_at')
    )

  @staticmethod
  def to_tuple(payment: Payment) -> tuple:
    return(
      payment.getOrderId(),
      payment.getMethod(),
      payment.getPaidAmount()
    )