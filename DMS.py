patient = [[{'Name':'Prem','Phone':123456789}],[{'Name':'Pavan','Phone':121212}]]

appointments = []

doctor = [
    [{'Name':"Surender","Room No.":102,"Specialization":'Neurology','Timing':'10:00 AM - 02:00 PM'}],
    [{'Name':"Prakash","Room No.":104,"Specialization":'Cardiology','Timing':'09:00 AM - 01:00 PM'}],
    [{'Name':"Malathi","Room No.":108,"Specialization":'General','Timing':'03:00 PM - 07:00 PM'}],
    [{'Name':"Suresh","Room No.":202,"Specialization":'Fever','Timing':'03:00 PM - 07:00 PM'}]
]

admin = [
    [{"Name":"Ramkumar","Password" : 123}]
]

# ------------ Hospital - Info ------------
class Hospital :
    def name_board(self):
        print("\n")
        print('------------------------------------------------------------------------------------')
        print("\t\t\t Lakshmana Multi-Speciality Hospital")
        print("\t\t\tThiruparankundram Main Road , Madurai")
        print("\t\t\t       Phone : 0452-23456789")
        print('------------------------------------------------------------------------------------')
        print("\n")

    def doc_details (self):
        print("\t\t Doctors Info")
        for i in doctor:
            print(i)
        print('\n')
        print('------------------------------------------------------------------------------------')

# ------------ Patient ------------
class Patient(Hospital):
    def details(self):
        name = input("Enter the name : ")
        # doc = input("Enter the Doctor Name : ")
        reason = input("Enter the reason to visit : ")

        for r in doctor:
            if reason == r[0]['Specialization']:
                print(f'Dear {name},your doctor has appointed successfully')
                print("Your Doctor : ",r[0])
                appointments.append({'Name':name,"Doctor-info":r[0],"Reason":reason})
                break

        else : 
            print("Your Doctor is not available at the moment")
            

        # for doctors in doctor:
        #     info = doctors[0]
        #     if doc == info['Name']:
        #         print('Dear',name,'Your Doctor appointed successfully')
        #         appointments.append({'Name':name,"Doctor":doc,"Reason":reason})
        #         break

            # else:
            #     print("Doctor doesn't exist")
        
            
# ------------ Admin ------------
class Admin(Patient):
    def add_doc(self):
        name = input("Enter the name of the doctor : ")
        spec = input("Enter the specialization of the doctor : ")
        room_no = int(input("Enter the room no : "))
        timing = input("Enter the timings : ")

        doctor.append([{"Name":name,"Room No.":room_no,"Specialization":spec,"Timing":timing}])

        print(f"Doctor {name} has successfully added in the list")

        for doc in doctor:
            print('\n')
            print(doc)

    def del_doc(self):
        name = input("Enter the doctor name to remove in the list : ")


        for doc in doctor:
            if name == doc[0]['Name']:  
                doctor.remove(doc)
                print(f"Doctor '{name}' was successfully removed from the list")
                print(doc)       
                break

    def view_patient(self):
        print("\t Patient Details")
        for p in patient:
            print(p)


obj = Admin()

# while True : 
#     print("\n")
    # print("1. Patient Login")
    # print("2. Admin Login")
    # print("3. Exit")

    # choice = int(input("Enter the choice (1 / 2 / 3) : "))
    # if choice == 1:
while True:
    print('\n')
    print("1. Register")
    print("2. Login")

    choice = int(input("Enter the choice (1 / 2) : "))
    if choice == 1:
        name = input("Enter the name : ")
        ph = int(input("Enter the phone number : "))
        patient.append({"Name":name,"Phone":ph})
        print(f"Welcome '{name}', your registration has completed successfully ")
        patient.append({'Name':name,'Phone':ph})

            # else:
            #     ph = int(input("Enter the phone number : "))
            #     patient.append({"Name":name,"Phone":ph})
            #     print(f"Welcome '{name}', your registration has completed successfully ")


    elif choice == 2:
        name = input("Enter the name : ")

        for i in patient:
            n = i
            if name == n[0]["Name"]:
                print("User found")
                ph = int(input("Enter the phone number : "))
                print(f"{name} has login successfully")
                obj.name_board()
                obj.doc_details()
                obj.details()


            elif name != n[0]["Name"]:
                print("User not found")
                break

        if name == 'Ramkumar':
            pin = int(input("Enter the Pin : "))
            for p in admin:
                p_word = p
                if pin == p_word[0]['Password']:
                    print("Admin Successfully Logged in")
                    while True:
                        print('\n')
                        
                        print("1. Add Doctor")
                        print("2. Delete Doctor")
                        print("3. View all patients")
                        print("4. View all appointments")
                        print("5. Exit")

                        choice = int(input("Enter the choice (Add Doctor-1 , Delete Doctor-2 , View all patients-3 , View all appointments-4 , Exit-5) : "))

                        if choice == 1:
                            obj.name_board()
                            obj.add_doc()
                            print('------------------------------------------')

                        elif choice == 2:
                            obj.name_board()
                            obj.del_doc()
                            print('------------------------------------------')


                        elif choice == 3:
                            obj.name_board()
                            obj.view_patient()
                            print('------------------------------------------')

                        elif choice == 4:
                            obj.name_board()
                            
                            print("\t List of appointments")
                            for ap in appointments:
                                print('\n')
                                print("Name   : ",ap['Name'])
                                print("Doctor-info : ",ap['Doctor-info'])
                                print("Reason :",ap['Reason'])
                            print('------------------------------------------')
                
                        elif choice == 5:
                            break
        # for i in patient:
        #     n = i
        #     if name != n[0]['Name']:
        #         print("User name doesn't exist")
        #         break

        # else:   
            # ph = int(input("Enter the phone number : "))
            # print(f"{name} has login successfully")
            # obj.name_board()
            # obj.doc_details()
            # obj.details()


                # ph = int(input("Enter the phone number : "))
                # for names in patient:
                #     n = names
                #     if name == names['Name']:
                #         print(f"{name} has login successfully")
                # obj.name_board()
                # obj.doc_details()
                # obj.details()

           

    # elif choice == 2:
    #     while True:
    #         print('\n')
            
    #         print("1. Add Doctor")
    #         print("2. Delete Doctor")
    #         print("3. View all patients")
    #         print("4. View all appointments")
    #         print("5. Exit")

    #         choice = int(input("Enter the choice (Add Doctor-1 , Delete Doctor-2 , View all patients-3 , View all appointments-4 , Exit-5) : "))

    #         if choice == 1:
    #             obj.name_board()
    #             obj.add_doc()
    #             print('------------------------------------------')

    #         elif choice == 2:
    #             obj.name_board()
    #             obj.del_doc()
    #             print('------------------------------------------')


    #         elif choice == 3:
    #             obj.name_board()
    #             obj.view_patient()
    #             print('------------------------------------------')

    #         elif choice == 4:
    #             obj.name_board()
                
    #             print("\t List of appointments")
    #             for ap in appointments:
    #                 print('\n')
    #                 print("Name   : ",ap['Name'])
    #                 print("Doctor : ",ap['Doctor'])
    #                 print("Reason :",ap['Reason'])
    #             print('------------------------------------------')
                    
    #             # print(appointments)

    #         elif choice == 5:
    #             break

    # elif choice == 3:
    #     break