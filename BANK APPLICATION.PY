class Bank():
    Branch = 'Marathahalli'
    IFSC   = 'BANK0000420'
    ROI    =  0.07   
    def __init__(self,name,MobNo,Aadhar,gender,Bal,pin):
        self.name    = name
        self.MobNo   = MobNo
        self.Aadhar  = Aadhar
        self.gender  = gender
        self.Bal     = Bal
        self.pin     = pin
    
    def Details (self):
        print(f'Name           = {self.name}')
        print(f'Mobile         = {self.MobNo}')
        print(f'Aadhar Number  = {self.Aadhar}')
        print(f'gender         = {self.gender}')
    
    @classmethod
    def updateBranch(cls):
            cls.Branch = 'WhiteFeild'
       
    def withdraw(self):
            count = 3
            while count != 0:
                print(f'no _of_Attempts is {count}')
                if self.Password()==self.pin:
                    amount = int(input('enter the amount to withdraw :'))
                    if self.Bal >= amount:
                        if 100 <= amount <= 10000:
                            if amount % 100 == 0:
                                self.Bal -= amount
                                print('Debited Successfully...')
                                print(f'Available Bal is {self.Bal}')
                                break
                            else:
                                print('Incorrect Denominations')
                        else:
                            print('Enter Valid Amount')
                    else:
                        print('InSufficient Bal...')
                else:
                    print('invalid pin')
                    count -= 1
            else:
                print('Try After 24 hours')

    def Deposit(self):
            cash = int(input('enter the amount to deposit :'))
            if 100 <= cash <= 100000:
                if cash % 100 == 0:
                    self.Bal += cash
                    print('Amount Credited Successfully..')
                    print(f'Updated Bal is {self.Bal}')
                else:
                    print('Incorrect Denominaters')
            else:
                print('Enter Valid amount')

    def CheckBal(self):
            count = 3
            while count != 0:
                print(f'No_of_Attemprts is {count}')
                if self.Password() == self.pin:
                    print(f'Available Bal is {self.Bal}')
                    break
                else:
                    print('Invalid pin')
            else:
                print('Try Again After 24-hours')
        
    @staticmethod
    def Password():
            lock_pin = int(input('enter the 4-digit pin :'))
            return lock_pin
        
    def ChangePin(self):
            if self.Password() == self.pin:
                self.pin = int(input('enter the 4-digit pin :'))
                print('Password Changed Succesful')

user1 = Bank('virat',9008877667,123456789012,'Male',200000,1234)
user2 = Bank('Hardik',7676277885,908765434212,'Male',50000,4321) 
user3 = Bank('Bombra',7675877876,9082676434232,'Male',50000,7676)

# user1.withdraw()
# user1.Deposit()
# user2.ChangePin()
# user3.CheckBal()

