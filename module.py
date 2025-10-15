#print(help(moduelname))
# import math or import math as m
# from math import pi so instead of m.pi for pi you just put pi
# local then enclosed then global then buiilt in - ifyou  from math import e then e is built in
# if __name__ ='__main__' that means its being run because when you import a thing it runs in teh background but htat is fyou ever make your own thing is how you specificy what to run for example if i run script one then __name__
#will be equal to main only for script one. basically all it does is this
#run this code only if this is the file being used like ohterwise when i import my .py file all of it would run and stuff which we don't want
#there is a list() and set () and tuple () and dict()
class car :
    def __init__(self, name, price):  # this says teh attrithbutes the car "self" has
        self.name = name
        self.price = price
# = and : are different = assigns and : says x should be this and that multiple things yk it just imformations not assignted things
#class Dog:
    #def setup(self, name):
     #   self.name = name
#
#dog1 = Dog()       # Object created
#dog1.setup("Buddy")  # Now we manually call setup()
#print(dog1.name)
this shows how init would be without init