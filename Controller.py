from Service import *
from Object import *
from typing import List, Tuple

class Controller:
  def __init__(self):
    self.member_service = MemberService()
    self.product_service = ProductService()
    self.order_service = OrderService()
    self.current_user: Member = None

  def _login_menu(self):
    print("==========================")
    print("     온라인 스토어      ")
    print("==========================")
    print("1. 회원가입")
    print("2. 로그인")
    print("0. 프로그램 종료")
    print("==========================")
    return input("메뉴 번호를 선택하세요: ")

  def _main_menu(self):
    print("==========================")
    print("      메인 메뉴       ")
    print("==========================")
    print("1. 상품 목록 조회")
    print("2. 상품 검색")
    print("3. 주문하기")
    print("4. 주문 내역 조회")
    print("5. 로그아웃")
    print("0. 프로그램 종료")
    print("==========================")
    return input("메뉴 번호를 선택하세요: ")

  def _register_member(self):
    print("--- 회원 가입 ---")
    while True:
      username = input("아이디를 입력하세요: ")
      if username:
        self.member_service.MemberDAO.check_duplication('username', username)
      password = input("비밀번호를 입력하세요: ")
      email = input("이메일을 입력하세요: ")
      if email:
        self.member_service.MemberDAO.check_duplication('email', email)
      name = input("이름을 입력하세요: ")

      new_member = Member(username=username, password=password, name=name, email=email)
        
      if self.member_service.register_member(new_member):
        print(f"{name}님, 회원가입이 완료되었습니다.")
        break
      else:
        print("회원가입에 실패했습니다.")
        break

  def _login(self):
    print("--- 로그인 ---")
    username = input("아이디: ")
    password = input("비밀번호: ")

    member = self.member_service.login(username, password)

    if member:
      self.current_user = member
      print(f"{member.getName()}님 환영합니다!")
    else:
      print("아이디 또는 비밀번호가 일치하지 않습니다.")

  def _show_products(self):
    print("--- 상품 목록 ---")
    products = self.product_service.get_all_products()
    if not products:
      print("상품이 없습니다.")
      return []

    print("ID | 상품명 \t\t| 가격 \t\t| 재고 | 상태")
    print("-" * 40)
    for p in products:
      status = "품절" if p.getStock() == 0 else "판매중"
      print(f"{p.getId():<2} | {p.getName():<10}\t| {p.getPrice():>10,}\t| {p.getStock()}\t| {status}")
    print("-" * 40)
    return products

  def _search_products(self):
    print("--- 상품 검색 ---")
    keyword = input("검색할 상품명 키워드를 입력하세요: ")
    products = self.product_service.search_prodcuts(keyword)

    if not products:
      print(f"{keyword}에 대한 검색 결과가 없습니다")
      return

    print(f"\n--- 🔎 '{keyword}' 검색 결과 ---")
    print("ID | 상품명 \t\t| 가격 \t\t| 재고 \t| 상태")
    print("-" * 40)
    for p in products:
        status = "품절" if p.getStock() == 0 else "판매중"
        print(f"{p.getId():<2} | {p.getName():<10}\t| {p.getPrice():>10,}\t| {p.getStock()}\t| {status}")
    print("-" * 40)

  def _place_order(self):
    if not self.current_user: return

    products = self._show_products()
    if not products: return
    
    print("--- 주문하기 ---")

    items_data: List[Tuple[int, int]] = []

    while True:
      try:
        product_id = int(input("주문할 상품 ID를 입력하세요 (종료: 0): "))
        if product_id == 0: break

        selected_product = self.product_service.get_product_by_id(product_id)
        if not selected_product:
          print("유효하지 않은 상품 ID입니다.")
          continue

        quantity = int(input(f"{selected_product.getName()}의 수량을 입력하세요: "))

        if quantity <= 0:
          print("수량은 1 이상이어야 합니다.")
          continue

        items_data.append((product_id, quantity))
        print(f"장바구니에 {selected_product.getName()} {quantity}개가 담겼습니다.")

      except ValueError:
        print("숫자만 입력해주세요.")

    if not items_data:
      print("주문을 취소합니다.")
      return

    print("주문 및 결제 처리 중...")
    order_id = self.order_service.create_order_and_pay(self.current_user.getId(), items_data)

    if order_id:
      print(f"주문 및 결제가 성공적으로 완료되었습니다! (주문 번호: {order_id})")
    else:
      print("주문 처리 실패.")

  def _show_my_orders(self):
    if not self.current_user: return

    member_id = self.current_user.getId()
    print(f"--- {self.current_user.getName()}님의 주문 내역 ---")
    orders = self.order_service.get_member_orders(member_id)

    if not orders:
      print("주문 내역이 없습니다.")
      return

    print("번호 | 총액 \t\t| 상태 \t\t| 날짜")
    print("-" * 50)
    for o in orders:
      print(f"{o.getId():<4} | {o.getTotalPrice():>10,}\t| {o.getStatus():<10}\t| {o.getCreatedAt().strftime('%Y-%m-%d')}")
    print("-" * 50) 

    try:
      detail_id = int(input("상세 조회를 원하는 주문 번호를 입력하세요 (취소: 0): "))
      if detail_id == 0: return

      items = self.order_service.get_order_details(detail_id)
      if not items:
        print("해당 주문 번호의 상세 정보가 없거나, 접근할 수 없습니다.")
        return

      print(f"\n[주문 번호: {detail_id} 상세]")
      print("상품 ID | 수량 | 가격")
      for item in items:
        print(f"{item.getProductId():<7} | {item.getQuantity():<3} | {item.getPrice():,}")

    except ValueError:
      print("숫자만 입력해주세요.")
    except Exception as e:
      print(f"상세 조회 오류: {e}")

  def run(self):
    while True:
      try:
        if self.current_user is None:
          choice = self._login_menu()

          if choice == '1':
            self._register_member()
          elif choice == '2':
            self._login()
          elif choice == '0':
            print("프로그램을 종료합니다.")
            break
          else:
            print("유효하지 않은 메뉴 선택입니다. 다시 선택해주세요.")

        else:
          choice = self._main_menu()

          if choice == '1':
            self._show_products()
          elif choice == '2':
            self._search_products()
          elif choice == '3':
            self._place_order()
          elif choice == '4':
            self._show_my_orders()
          elif choice == '5':
            print(f"{self.current_user.getName()}님, 로그아웃 되었습니다.")
            self.current_user = None
          elif choice == '0':
            print("프로그램을 종료합니다.")
            break
          else:
            print("유효하지 않은 메뉴입니다. 다시 선택해주세요.")

      except Exception as e:
        print(f"시스템 오류 발생: {e}")