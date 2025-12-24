#----------------------User Class-------------------
class User:
    def __init__(self,username):
        self.username=username
    def __str__(self):
        return self.username

#----------------------Message Class-------------------
class Message(User):
    def __init__(self,sender,text):
        self.sender=sender
        self.text=text

    def display(self):
        print(f"{self.sender}:{self.text}")

#----------------------ChatRoom Class-------------------
class ChatRoom(Message):
    def __init__(self,room_name):
        self.room_name=room_name
        self.users=[]
        self.messages=[]

    #User join chatroom
    def join(self,user):
        if user not in self.users:
            self.users.append(user)
            print(f"{user} joined {self.room_name}")
    
    #user leaving chatroom
    def leave(self,user):
        if user in self.users:
            self.users.remove(user)
            print(f"{user} left the chatroom")
    
    #sending messages 
    def send_message(self,user,text):
        if user in self.users:
            msg=Message(user,text)
            self.messages.append(msg)
        else:
            print("User not in chatroom")
    
    #view chat history 
    def show_chat_history(self):
        print("\n Chat History:")
        if not self.messages:
            print("No messages yet.")
        for msg in self.messages:
            msg.display()

#----------------------Main-------------------
print("Welcome to the Chat System...")

username=input("Enter your name:- ")
room_name=input("Enter the chatroom name:- ")

user=User(username)
room=ChatRoom(room_name)


while True:
    print(f"\n======= {room.room_name} Menu =======")
    print("1.Join Chatroom")
    print("2.Send Message")
    print("3.View Chat History")
    print("4.Leave ChatRoom")
    print("5.Exit")

    choice=input("Enter your choice:- ")

    if choice=="1":
        room.join(user)
    elif(choice=="2"):
        msg=input("Enter your message:- ")
        room.send_message(user,msg)
    elif(choice=="3"):
        room.show_chat_history()
    elif(choice=="4"):
        room.leave(user)
    elif(choice=="5"):
        print("Exiting chat.BYE!!!")
        break

    else:
        print("Invalid chocie.Try again.")

    
    