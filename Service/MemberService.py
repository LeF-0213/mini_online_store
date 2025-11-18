from dao.MemberDAO import MemberDAO
from Object.Member import Member

class MemberService:
  def __init__(self):
    self.MemberDAO = MemberDAO()

  def register_member(self, member: Member) -> bool:
    if self.MemberDAO.check_duplication('username', member.getUsername()):
      print("이미 존재하는 아이디입니다.")
      return False
    elif self.MemberDAO.check_duplication('email', member.getEmail()):
      print("이미 존재하는 이메일입니다.")
      return False

    return self.MemberDAO.insert_member(member)

  def login(self, username: str, password: str) -> Member:
    member = self.MemberDAO.select_member_by_username(username)

    if member is None:
      return None
    
    if member.getPassword() == password:
      return member
    else:
      return None


  