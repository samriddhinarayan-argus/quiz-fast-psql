
from passlib.context import CryptContext

pwd_cxt = CryptContext(schemes=['bcrypt'],deprecated = "auto")

class Hash():
    def crypt(password:str):
        return pwd_cxt.hash(password)
    
    def verify(hash_pwd,plain_pwd):
        return pwd_cxt.verify(plain_pwd,hash_pwd)