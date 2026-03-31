##DEF

#def hello(to="world"):
#    print("hello", to)

#hello()
#name = input("what's your name?")
#hello(name)

#-------------

def main():
    name=input("whats your name?") #defining my variable called name and assigning it to returned value of input function
    hello()# now im just calling hello function

def hello(): #now in my hello function which rn is not taking any arguments
    print("hello", name) #here im passing print in hello comma and them immediately passing in name(the variable) into which i got the users input
    
#the catch is name exist now only in main function


main()