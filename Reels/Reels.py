import Login.SIgnIn as s
#from Login.SIgnIn import sign_in #to import specific function from the module or class
class Reels:
    def create_reel(self,content):
        si=s.SignIn('Raj',12345) 
        #class name is SignIn
        si.sign_in()#function name sign_in
        print("Creating a new reel with the content:",content)
    def share_reel(self,reel_id):
         print("Sharing reel with ID",reel_id)
reel=Reels()
reel.create_reel("My new reel content")
reel.share_reel(123)


# To run: Direct run button is not possible as python version is more than 3.10
# python -m Reels.Reels
#         m=module   folder_name.file_name