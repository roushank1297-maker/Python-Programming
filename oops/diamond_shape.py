class A:
    def set(self):
        print("This is a method from class A")

class B(A):
    def set(self):
        print("This is a method from class B")
    

class C(A):
    def set(self):
        print("This is a method from class C")
    

class D(B, C):
    def set(self):
        print("This is a method from class D")
    

a = A()
b = B()
c = C()
d = D()