# Print is a function block of code used 
# used for the oerform action
print("Raju Kumar")
# task
print("Data","Science","Mentorship","Program","By","CampusX",sep="-")
calsius=10
fahreheit=(calsius*9/5)+32
print(fahreheit)
 # integer data type 
print("Hello",end='-')
print("World")
print(1e309)
import math
print(math.inf)
# Float data type 
print(3.14)
print(1.7e309)
print("Raju",2 ,sep="\n")
print(True,False)
print(True,False ,sep="\n")
# Lists in the python is same as arrays 
# in the c++ or in the java 
# Used to store the diff type of the items
# of the values of the diff data types
print([1,2,3,4,5])
my_list=[1,2,3,'Hello',3.14]
print(my_list)
# How to access the the items of the list data type
print(my_list[0]) # Access through the index of the data type
# Lists are the mutalbe means can be changed
my_list=[1,2,'raju',1.3]
my_list[2]='Kumar'
print(my_list)
# Tuple is a data type which are immutable used for
# store the items of the data type or collection of the 
# values of the diff data structures
my_tuple=((1,2,'Raju',3.14,'Kumar','Deewan'))
# Can be the items of the tuple be access by the 
# index of the values
print(my_tuple)
print(my_tuple[0])
His_tuple=(1,)
print(His_tuple[0])
# Tuple without paranthesis
without_parethesis=1,2,3,4
print(without_parethesis[-1])
print(without_parethesis)
print(type(without_parethesis))
person = ('raju', 25, 'Engineer')
name, age, job = person
print(name)   # raju
print(age)    # 25
print(job)    # Engineer
# Sets are also the data types used to store the 
# the items or the collection of the diff items 
set={1,2,3,4,'raju'}
print(set)
print(type(set))
set.remove('raju')
set.add('Hi')
print(set)
set1={1,2,3,3,3}
print(set1)
s={1,2,3}
print(2 in s)
if (2 in s):
    print(2,"is in s")
else:
    print(2, "is not in s")
# Dictionary is a data  structure used to store the key
# value pairs  Structure-> key-value
Dict={'name':'raju','betch':26}
print(Dict)
print(type(Dict))
# 2nd way to create a dictionary
mydict = dict (name='Raju', age=19 , city='Nawabshah')
print(mydict)
# Empty dict
empty_dict={}
print(empty_dict)
# the items key:values can be access by the key not by the indexing
print(mydict['name'])
print(mydict['age'])
print(mydict['city'])
print(mydict.get('name'))
print(mydict.get('age'))
print(mydict.get('city'))
# How add new key pair
my_dict1={name:'Raju',age:19,'city':'Nawabshah'}
my_dict1['caste']='Deewan'
print(my_dict1)



    

