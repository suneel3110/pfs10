"""
Tokens --> Tokens are the building blocks for a script...
keywords,Literals,Identifiers,Punctuators,Variables,Operators...

Keywords --> keywords are the reserved words in python.
             They are 35 keywords in python,which have their own meaning...
               ( if,else,for,while,true,false,none etc... )
             All keywords are lowercase except True,False,None.
             
Variables --> It is a storage palceholder.It is a named memory location,which holdes value...
              -> we can use underscore(" _ ")as a variable,we can start with uppercase,lowercase,but we cannot start
                 with a number,symbol,spaces in between.

name="Munna"
place="vizag"
batch="pfs-vsp-010"
age=100
#print(name,place,batch,age)


#a=120
#a,b=a,10
#print(a,b)
#a==12
#print(a)

#a,b='munna',66
#print(a,b)


a,b='madhan',23
print(a,b)

# IDENTIFIERS --> Names given to variables,functions,classes,modules....
               # They also follow the rules of variables.

# LITERALS --> These are the constants assigned to a variable.


#name='munna'
#age=100
#location='vizag'
#job=True
#print(name)
#print(type(name),name,type(age),age,type(location),location,type(job),job)

# PUNCTUATORS --> They help us in storing data -> [],{},().
# LIST-[] , TUPLES-(), SET & DICTIONARY-{}


#OPERATORS -->Operators will perform operations over operands
# +, -,* ,/ , %, **, //


price=1250
discount=0.10
tax=0.05
bill=price-(price*discount)
final_bill=bill+(bill*tax)
print(final_bill)



#DATATYPES -->NUMERIC DATATYPE,BOOLEAN,NONE,STRING,LIST,TUPLE,SET,DICTIONARIES,MAPPING.
#PYTHON is a implicit type
#NUMERIC -->int,float,complex.

#int
age=100
print(age)
print(type(age))

#float
price=89.31
print(price)
print(type(price))

#complex
value=221-3j
print(value)
print(type(value))


#BOOLEAN -->VALIDATION IN TRUE OF FALSE
val=True
print(val)
print(type(val))


#TYPECONVERSION -->CHANGING THE DATATYPE FROM ONE TO ANOTHER
#EVERY BUILD-IN DATATYPE IS A BUILD-IN FUNCTION
age=9
b=float(age)
c=float()
d=complex(b)
print(b)
print(age)
print(type(b))
print(d)
print(c)
e=bool(d)
print(e)
"""

#float
score=13.13  #float->int
a=int(score)
print(a)

b=complex(score)
print(b)    #float->complex

c=bool(score)
print(c)   #float->bool


#bool
valid=True
print(int(valid)) #bool->int
print(float(valid))#bool->float
print(complex(valid))#bool->complex

#complex
value=31+10j

print(int(value.real)) #complex->int
print(float(value.real))#complex->float
print(bool(value))#complex->bool














