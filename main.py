import random
import string

passwords = {}

try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, password = line.strip().split(":")
            passwords[website] = password
except:
    pass

def generate_password():
    p_len = int(input("Enter length of password: "))
    char = string.ascii_letters + string.digits + "!£$%^&*@#"
    password = "".join(random.choice(char) for _ in range(p_len))
    return password

while True:
    print("\n------PERSONAL PASSWORD MANAGER------")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Generate Password")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        site = input("Enter website: ")
        password = input("Enter password: ")

        passwords[site] = password
        
        with open("passwords.txt", "a") as file:
            file.write(f"{site} : {password}\n")
        
        print("\nPassword saved!")
    
    elif choice == "2":
        if not passwords:
            print("\nNo passwords found!")
        else:
            for site,password in passwords.items():
                print(site, ":", password)
    
    elif choice == "3":
        print("\nGenerated password:", generate_password())
    
    elif choice == "4":
        print("\nGoodBye.....")
        break
    
    else:
        print("Invalid input!")Commit at 2026-03-25T05:38:25.382203
Commit at 2026-06-07T10:39:51.703325
Commit at 2026-09-30T02:47:24.815744
Commit at 2026-11-27T03:47:07.922896
Commit at 2026-08-30T22:29:39.035384
Commit at 2026-01-01T01:26:59.166990
Commit at 2026-08-30T09:16:46.274374
Commit at 2026-06-10T13:27:49.406561
Commit at 2026-01-26T05:42:39.529531
Commit at 2026-01-29T05:07:26.669034
Commit at 2026-11-14T13:43:35.805833
Commit at 2026-01-23T09:48:19.934110
Commit at 2026-03-25T12:21:43.073352
Commit at 2026-07-13T06:13:41.222020
Commit at 2026-10-28T14:30:44.349401
Commit at 2026-06-05T17:54:10.474672
Commit at 2026-06-13T17:25:14.597802
Commit at 2026-12-06T05:54:24.718653
Commit at 2026-01-15T14:00:13.882174
Commit at 2026-05-20T23:07:11.015661
Commit at 2026-10-01T14:04:43.138643
Commit at 2026-06-06T08:37:02.273376
Commit at 2026-10-02T21:50:08.400478
Commit at 2026-12-03T01:56:25.518548
Commit at 2026-05-09T00:06:26.652434
Commit at 2026-01-12T04:35:01.784060
Commit at 2026-01-07T23:35:20.912877
Commit at 2026-08-29T21:41:49.027755
Commit at 2026-10-18T06:56:47.154308
Commit at 2026-05-08T16:36:31.282770
