# BOOTSTRAP_PROJECT

I have 6 separate files in this project

bootstrap.py:
 - this contains my bootstrap subproject, where i reimplement the C version of the HashTable in python, and make extra additions (such as
   keeping track of resizing / collision)
 - there is also a BST implementation

workout.py:
 - this is the bulk of the code, and where the User, Exercise, and Workout classes are all defined. Additionally, there is a wide array
   of functions: different user selection menus, update methods, and get methods. These are all very important in creating a versatile
   workout tracker

main.py:
 - this is where the main() is located and what ends up executing.

testing.py:
 - this is where the unit tests for my hashtable are located

timecomplexity.py:
 - this is one of the time complexity tests, showing how long insertion into a hashtable is (the ocassional resizing spike)

timecomplexity1.py:
 - compares using python's built in dict compared to the hashtable
