from Object.Member import Member

class MemberDTO:
  @staticmethod
  def to_object(data: dict) -> Member:
    if not data:
      return None

    return Member(
      id = data.get('id'),
      username = data.get('username'),
      password = data.get('password'),
      name = data.get('name'),
      email = data.get('email'),
      regdate = data.get('regdate')
    )

  @staticmethod
  def to_tuple(member: Member) -> tuple:
    return (
      member.getUsername(),
      member.getPassword(),
      member.getName(),
      member.getEmail()
    )