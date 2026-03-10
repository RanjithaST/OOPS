class SignIn:
    def __init__(self,name,password):
        self.name=name
        self.password=password
    def sign_in(self):
        print("Signing in with username",self.name,self.password)