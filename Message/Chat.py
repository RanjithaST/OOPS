# import Login.SIgnIn as s
# class Chat:
#     def chat(self,sendMessage):
#         si=s.SignIn('Joy',5674)
#         si.sign_in()
#         print("Message sent",sendMessage)
# c=Chat()
# c.chat("Hii hello")

import Login.SIgnIn as s
class Chat:
    si=s.SignIn('Joy',5674)
    def chat(self,sendMessage):
        Chat.si.sign_in() #or self.si.sign_in()
        print("Message sent",sendMessage)
    def displayUserName(self):
        print("Displaying user name",Chat.si.name)
c=Chat()
c.chat("Hii hello")
c.displayUserName()
