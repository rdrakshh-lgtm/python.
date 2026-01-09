x = 5
print(type(x)) 




x = "Hello World"
print(type(x))		


x = 20
print(type(x))		




x = 20.5
print(type(x))			


x = 1j	
print(type(x))	


x = ["apple", "banana", "cherry"]
print(type(x))	


		
x = ("apple", "banana", "cherry")
print(type(x))		



x = range(6)
print(type(x))	
	

x = {"name" : "John", "age" : 36}
print(type(x))	
		

x = {"apple", "banana", "cherry"}
print(type(x))			


x = frozenset({"apple", "banana", "cherry"})
print(type(x))		



x = True
print(type(x))			



x = b"Hello"
print(type(x))	
		


x = bytearray(5)
print(type(x))	

		
x = memoryview(bytes(5))
print(type(x))	

		

x = None
print(type(x))	




x = str("Hello World")		
x = int(20)		
x = float(20.5)		
x = complex(1j)	
x = list(("apple", "banana", "cherry"))		
x = tuple(("apple", "banana", "cherry"))	
x = range(6)
x = dict(name="John", age=36)		
x = set(("apple", "banana", "cherry"))	
x = frozenset(("apple", "banana", "cherry"))	
x = bool(5)		
x = bytes(5)		
x = bytearray(5)	
x = memoryview(bytes(5))






print("Hello")
print('Hello')




print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')



a = "Hello"
print(a)



a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)



a = '''Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.'''
print(a)




a = "Hello, World!"
print(a[1])



for x in "banana":
  print(x) 




a = "Hello, World!"
print(len(a))




txt = "The best things in life are free!"
print("free" in txt)




txt = "The best things in life are free!"
print("expensive" not in txt)




txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")




b = "Hello, World!"
print(b[2:5])




b = "Hello, World!"
print(b[:5])



b = "Hello, World!"
print(b[2:])


b = "Hello, World!"
print(b[-5:-2])



a = "Hello, World!"
print(a.upper())



a = "Hello, World!"
print(a.lower())



a = " Hello, World! "
print(a.strip()) # returns "Hello, World!"



a = "Hello, World!"
print(a.replace("H", "J"))



a = "Hello, World!"
print(a.split(",")) # returns ['Hello', ' World!']



a = "Hello"
b = "World"
c = a + b
print(c)



a = "Hello"
b = "World"
c = a + " " + b
print(c)




age = 36
txt = f"My name is John, I am {age}"
print(txt)



price = 59
txt = f"The price is {price} dollars"
print(txt)



price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)



txt = f"The price is {20 * 59} dollars"
print(txt)



txt = "Hello, welcome to my world."

x = txt.startswith("Hello")

print(x)



txt = "Hello, welcome to my world."

x = txt.startswith("wel", 7, 20)

print(x)



txt = "Hello, welcome to my world."

x = txt.find("welcome")

print(x)