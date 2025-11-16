# Tis is a proccess of accessing parent class consturctor from child class constructor when parent class constructor is
#  overriden with child class constructor 
# this con be achived in those way.
      # 1. superclass ( super().__init__() )
      # 2. class refference ( class ref __init__(self) ) 

# EXAMPLE

class  version1:
    def __init__(self,chat,audiocall):
        self.chat = chat
        self.audiocall = audiocall
    def Features (self):
        print (f'chat={self.chat}')
        print (f'audiocall={self.audiocall}')
    
class version2 (version1):
    def __init__(self,chat,audiocall,status,vidieocall):
        super().__init__(chat,audiocall,)
        self.status = status
        self.vidieocall = vidieocall
    
    def Features(self):
        super().Features()
        print(f'status={self.status}')
        print(f'vidieocall={self.vidieocall}')

class version3(version2):
    def __init__(self,chat,audiocall,status,vidieocall,payment,AI):
      version2.__init__(self,chat,audiocall,status,vidieocall)
      self.payment = payment
      self.AI = AI
    
    def Features(self):
        super().Features()
        print(f'payment={self.payment}')
        print(f'AI={self.AI}')

user1=version3('HI','possible','Good morning','NOT New','100 Rs','WELCOME')
user1.Features()
# user1=version2('HI','possible','Good morning','NOT New')
# user1.Features()
