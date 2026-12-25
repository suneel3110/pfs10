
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
