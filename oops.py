#oops:
# class create  and objects:
'''class student:
    instutite='q-spiders'
    course='python'
    branch_loc='jntu'
abhi=student()
dinesh=student()#created an object with name of dinesh.
abhi.phno=123456789
dinesh.phno=9491984039 #  here i add a specific data using object method.these is object method which will effect on only particular object
student.branch_loc='panjagutta' # here i uesd class to change the generic data which will effect all the objects using class name,these is class method which will effect on all the object related to class
print(dinesh.branch_loc,dinesh.phno)
print(abhi.branch_loc,abhi.phno)
print(dinesh.__dict__) #these is the statement to see the dictionary of an object.
print(student.__dict__)'''

#
'''class student:
    instutite='q-spiders'
    course='python'
    branch_loc='jntu'
    def details(self,name,age,phno):
        self.name=name
        self.age=age
        self.phno=phno
    def chng_age(self,new_age):
        self.age=new_age
    def display(self):
        print(self.instutite,self.course,self.branch_loc,self.name,self.phno,self.age)
    @classmethod   #here we used the decorator of class method should 
    def chng_course(cls,new_course): # in class method used cla as current class 
        cls.course=new_course
abhi=student()
dinesh=student()
dinesh.details('dinesh',21,1234567890)
abhi.details("abhi",22,987654321)
student.chng_course('java')
dinesh.display()
abhi.display()
dinesh.chng_age(22) # change the details in object using object method and in object method only self as dumby variable we used.
dinesh.display()'''
