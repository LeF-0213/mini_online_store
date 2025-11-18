from db_connector import db_connector
from Object.Member import Member
from dto.MemberDTO import MemberDTO
import MySQLdb

class MemberDAO:
  def insert_member(self, member: Member):
    db = db_connector.connect()
    if not db: return None

    sql = "INSERT INTO member(username, password, name, email) VALUES (%s, %s, %s, %s)"
    data = MemberDTO.to_tuple(member)
    cur = db.cursor()
    cur.execute(sql, data)
    db.commit()
    result = cur.rowcount > 0
    cur.close()
    db_connector.close()
    return result

  def select_member_by_username(self, username: str) -> Member:
    db = db_connector.connect()
    if not db: return None

    sql = "SELECT * FROM member WHERE username=%s"
    data = (username,)

    cur = db.cursor(MySQLdb.cursors.DictCursor)
    cur.execute(sql, data)
    row = cur.fetchone()

    result = MemberDTO.to_object(row)

    cur.close()
    db_connector.close()
    return result

  def check_duplication(self, column: str, value: str) -> bool:
    db = db_connector.connect()
    if not db: return True

    sql = f"SELECT COUNT(*) as count FROM member WHERE {column}=%s"
    data = (value,)

    cur = db.cursor(MySQLdb.cursors.DictCursor)
    cur.execute(sql, data)
    row = cur.fetchone()

    result = row['count'] > 0 if row else False

    cur.close()
    db_connector.close()

    return result
  