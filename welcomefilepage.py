import os 

def creatfile(filename):
    try: 
        with open(filename,'x') as f:
            print(f"FILE NAME {filename}:crated successfull")
    except FileExistsError:
        print(f"File name {filename } is already exists !!!")
    except Exception as e:
        print ("Any problem is ooccured !!!!")


def showall_file():
    files=os.listdir()
    if not files:
      print("EMPTY! no any file")
    else:
        print("Files in directory")
        for file in files:
            print(">> ",file)

def delete_file(filename):
    try:
        os.remove(filename)
        print(f"{filename}deleted successfully...")
    except FileNotFoundError:
        print("file is not present")
    except Exception as e:
        print("ANY Error.... ")
def readfile(filename):
    try:
        with open(filename,"r") as f:
          content=f.read()
          print(f"content of {filename }:\n{content}")

    except FileNotFoundError:
        print(f"{filename} is not found")
    except Exception as e:
        print(f"any error in {filename}")  

def edit_file(filename):
    try:
        with open(filename,'a') as f:
          content= input("enter data here:\n ")
          f.write(content+"\n")
          print(f"content added to {filename}successfull")

    except FileNotFoundError:
        print(f"{filename} is not found")
    except Exception as e:
        print(f"any error in {filename}")  

def  main():
    while True:
        print("THIS IS FILE ORGANIZER PROJECT ")
        print("1:Creat File")
        print("2:View All File")
        print("3:Delete File")
        print("4:Read File")
        print("5:Edit File")
        print("6:Exit ")
      
        choice=int(input("enter your choice ")) 
  
        if choice==1:
            filename =input("enter the filename to Create : " )
            creatfile(filename)
        elif choice==2:
            showall_file()
        elif choice==3:
            filename =input("enter the filename to Delete : " )
            delete_file(filename)
        elif choice==4:
            filename =input("enter the filename for Readding : " )
            readfile(filename)
        elif choice==5:
            filename =input("enter the filename for Editing : " )
            edit_file(filename)
        elif choice==6:
            print("Clossing the APP")
        else:
            print("..INVALID INPUT ..")


#  READY
if __name__=="__main__":
    main()
  
    




