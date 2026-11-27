print("===MY DIARY APP===")
print("1.write diary")
print("2.read diary")
print("3.clear diary")
print("4.exit")
choice=input("enter your choice(1/2/3/4):")
if choice=="1":
  message=input("how was your day")
  today=str(datetime.date.today())
with open("diary.txt","a")as file:
    file.write(today + "-" + message +"\n")
print("saved successfully")
elif choice=="2":
  try:
with open(diary.txt","r")as file:
    data=file.read()
   if data =="":
      print("diary is empty.")
else:
      print("---YOUR DIARY---")
      print(data)
except filenotfounderror:
    print("no diary found.write first")
elif choice=="3":
    with open("diary.txt","w")as file:
         file.write("")
   print("diary cleared")
elif choce=="4":
     print("bye!see you tomorrow")
else:
print("invalid choice")
