from hr import Hr
from dev import Dev
class EmpManage:
    empdetails = {}
    def addEmp(self):
        emp=None  # variable initialization
        eid = int(input("Enter employee id: "))
        if eid in EmpManage.empdetails: # check in dictionary if employee id already exists
            print("Employee id already exists. Please try again.")
        else:
            ename = input("Enter employee name: ")
            sal = float(input("Enter employee salary: "))
            ch=int(input("1.For Hr\n2 for Dev"))
            if ch==1:
                com=float(input("Enter commission of Hr: "))
                emp=Hr(eid,ename,sal,com)
            elif ch==2:
                bonus=float(input("Enter bonus of Developer: "))
                emp=Dev(eid,ename,sal,bonus)
            else:
                print("Invalid choice. Please try again.")
                
            
            EmpManage.empdetails[eid] =emp #{"name": ename, "salary": sal}
            print("Employee added successfully.")
            
    def displayEmp(self):
        if not EmpManage.empdetails:
            print("Employee not Exist.")
        else:
            for value in EmpManage.empdetails.values():
                print(f"{value}")
            # print("Employee is exist:")
        # print(EmpManage.empdetails)
        
    def searchEmp(self):
        eid = int(input("Enter employee id to search: "))
        if eid in EmpManage.empdetails:
            print(EmpManage.empdetails[eid])
        else:
            print("Employee with this id is not found.")
        #print("I am in Search Emp")
        
    def updateEmp(self):
        eid = int(input("Enter employee id to update: "))
        if eid in EmpManage.empdetails:
            newName = input("Enter new employee name: ")
            EmpManage.empdetails[eid].setName(newName)
            print("Employee name updated successfully...")
        #print("I am in Update Emp")
        
    def deleteEmp(self):
        eid = int(input("Enter employee id to delete: "))
        if eid in EmpManage.empdetails:
            print(f"Employee with {eid} id is deleted successfully.")
            del EmpManage.empdetails[eid]
        else:
            print("Employee with this id is not found.")
            return
        #print("I am in Delete Emp")

        