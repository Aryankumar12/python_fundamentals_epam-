# x = "aryan kuamr";

# # print("x" not in x);
# # print(x.upper());
# # print(x.strip());


# # print(x.split(" "))

# # print("this is the use of escape charater \n to add a new line");
# # y =10;

# # ans = f"aryankumar {y}"
# # print(ans);

# print(bool("Hellow"));


# z = 3;
# a = 32;
# print(type(a));

# print(z == a);
# print(z is a);


# if( 10<5):
#     pass
# else :
#     print("not accepted");

# i = 1;
# while i<5:
#     i = i+1;
#     if(i == 3):
#         print("this has been iterated");
#         continue;
#     print("Hellow");
    
    

# for i in range(1, 5):
#     print(i);





#python function now starting   

## create a function to calculate any numbe rof values   **kargs *args  
# def total(*numbers):
#     sum = 0;
#     for i in numbers:
#         sum = sum + i;
#     return sum;

# print(total(1, 2,3));




#python decorators 



# def upperCase(func):
#     def inner():
#         return func().upper();
#     return inner;
        

# @upperCase
# def solution():
#     return "Hellow";


# print(solution());


# def summer():
#     print("this is a summer");
    
# print(summer.__name__)


# get max value from an array using recursion


# def summer(arr , lenth):
    
#     if(lenth == 0):
#         return 0;
#     else:
#         return arr[lenth-1] + summer(arr, lenth-1) ;
# print(summer([1,3,2,5], 4));

# def greet(name):
#    x = f"Hello, {name}";
#    return x ;


# # Call greet
# print(greet("Emil"));

# import platform

# x = dir(platform)
# print(x)



# strings 


# string = "Hellow world";
# print(len(string));
# print(string.strip())  
# print(string.split(" "));

# print(string.replace("w", "x"));

# sdd = ["hello", "this", "python"];
# print(" ".join(sdd));

# email = input("Enter email of user");

# if "@" in email:
#     print("Validation successfull");
# else:
#     print("FAield");
    
# example = "aryandot1@gmail.com";

# arr = example.split("@");
# print(arr[-1]);



# tuples  are immutable in python

# tuple = (1, 2,3,4,5);
# print(tuple);


# tuple2 = ("aryan", 22);

# name , age = tuple2;

# print(name);
# print(age);


# a = 5;
# b = 6;
# a, b = b, a;
# print(b);


# def summer(a, b):
#     return ( a, b);

# x, y = summer(5, 6);

# print(x, y);

# tuple = (1, 2, 3);
# print(tuple[::-1]);




# lists are mutable in python  used everywhere 

# lists = [1, 2, 3];

# lists2 = [5, 6];

# print(lists *  3);

# print( 2 in  lists);
 
# def maxi(x):
#     maximum = 0; 
#     for i in x:
#         if(maximum< i):
#             maximum = i;
#     return maximum
# print(maxi([1, 2, 3, 5,6,6, 8]));


# listt = [1, 2,3,4];

# listt.append(5);


# listt.append(6);
# listt.remove(1);
# listt.insert(2, 10);

# listt.pop(3);
# listt.sort();



# listt = [i for i in range(0, 10)];

# listt = [i*i for i in range(0, 5)];
 

# matrix = [
#     [1, 2],
#     [3, 4]
# ]

# print(matrix[1][0]);

# for i in matrix:
#     for j in i:
#         print(j);
        

# print(listt);




### sets's
# no duplicate data unique values {} mutable , unordered we can 't get them by index


# num = {1, 2,3};


# s = set();

# print(type(s));


# num.add(5);
# num.remove(5);
# print(num);
# # num.discard(5);

# print(2 in num);

# num2 = {10, 11, 12, 1 , 2};
# print(num.union(num2));
# print(num.intersection(num2));
# print(num.difference(num2));
# print(num.symmetric_difference(num2));
# print(num.issubset(num2));
# print(num.issuperset(num2));
# # print(num.clear);

# print(num.update([7, 8, 9]));
# print(num);

# #if we want the set that not to be updatd we use frozenSet;




# dictionary in python 
 # are key value pair mapping 

# student = {
#     "name": "Aryan",
#     "age": 21
# }

# print(student["name"]);
# print(student.get("xx"));

# student["school"]= "prelude public school";


# student.pop("age");
# print(student);

# print(student.keys());
# print(student.values());
# print(student.items());    /// most important 


# for i in student:
#     print("the kyes are : "+ i);
# for i in student.items():
#     print(i[1]);

# s = "aabbccc"

# freq = {};

# for i in s:
#     if i  in freq:
#         freq[i] = freq[i]+ 1;
#     else:
#         freq[i] = 1;
    

# print(freq);



#python iterators generators, decorators
#iterators are used to iterate on any objects values one by one at at ime

# listt = [1,2,3,4];

# iterating = iter(listt); #pointer now has been attachd to each value in thelistt
# print(next(iterating));
# print(next(iterating));
# print(next(iterating));

# we can create our own iterators using iter and next functions inside class 
# x = 1;
# class Counter:

#     def __init__(self):
#         pass
#     def __iter__(self):
#         return self;
#     def __next__(self):
#         global x;
#         if x > 5:
#             raise StopIteration;
#         else:
#             val = x;
#             x = x+1;
#         return val;


# c = Counter();

# for i in c:
#     print(i);

#python generators are easy way to create iter 

# def count(n):
#     i = 1;
#     while(i<n):
        
#         yield i;

#         i = i+1;

# g = count(5);

# for i in g:
#     print(i);

# x = (i*i for i in range(5));   gives directly object values lazy evaluation


# for i in x:
#     print(i);

#decortors there is a function we wanted to add another function feaure to that function we use decorators
# decorators reutnr only function 
# def decorator(func):
#     def wrapper():
#         print("before");
#         func();
#         print("after");
#     return wrapper;

# @decorator
# def normal():
#     print("hellow");


# normal();





##### OOPS 


# class Student:
#     school = 'KIET';
#     def __init__(self, name, branch):
#         self.name = name;
#         self.branch = branch;
#         print("consturctor is called");
#     def retrive_name(self, name):
#         print(f"the naeme is :{name}");
#     def retrive_detail(self):
#         print(f"the name is {self.name} and the branch is {self.branch}");


# s = Student("aryan" , "cseai");

# s.retrive_detail()

#encapsulation 

# class Bank:
#     __balance = 0; # private variable
#     def __init__(self):
#         self.__balance = 0;
#     def get_balance(self):
#         print(f"the balance is {self.__balance}");
#     def set_balance(self, amount):
#         self.__balance = amount;
        

# sbi = Bank();

# print(sbi._Bank__balance);

# sbi.get_balance();

# sbi.set_balance(500);

# sbi.get_balance();

#inheritance

# class Animal :
#     def bark(self):
#         print("animal barking");

# class Dog(Animal):
#     def bark(self):
#         super().bark();  # to access parent method we use super key workd
#         print("dog barking");

# d  = Dog();
# a = Animal();
# # a.bark();
# d.bark();


#poloymorphism

# class Animal:
#     def sound(self):
#         print("animal sound");
        

# class Dog(Animal):
#     def sound(self):
#         print("dog barking");

# class Cat(Animal):
#     def sound(self):
#         print("cat meowing");


# animal = [Dog(), Cat()];
# for i in animal:
#     i.sound();


#abstraction

# import abc
# from abc import ABC, abstractmethod


# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
# class Circle(Shape):
#     def __init__(self, r):
#         self.r = r;
#     def area(self):
#         rr = 3.14 * self.r* self.r;
#         print(f"the area is{rr} ");

# c = Circle(5);

# c.area();


#magic methods

# class Student:
#     def __init__(self, name, listt_length):
#         self.listt_length = len(listt_length);
#         self.name = name;
#     def __str__(self):
#         return f"The name is {self.name} and the list length is {self.listt_length}"

#     def __repr__(self):
#             return "this is repr used for debugging" + self.listt_length;
    

# s = Student("aryan", [1,2,3,4]);

# print(s);


# class Add:
#      def __init__(self, value):
#         self.value = value;
#         pass;
#      def __add__(self, other):
#           return self.value + other.value;

# a = Add(5);
# b = Add(6);
# print(a+b); 

# class Mul:
#      def __init__(self, value):
#           self.value = value;
#      def __mul__(self, other):
#           return self.value * other.value;
# a = Mul(5);
# b = Mul(6);
# print(a*b);

# class FileManager:
#      def __init__(self):
#           self.file = open("file.txt", "w");
#      def __del__(self):
#           self.file.close();
#           print("file closed");



#to convert json to dict we use json module and json.loads function and to convert dict to json we use json.dumps function


    
        