# Q.1 Given a string s = "hello", how would you reverse it using slicing?
s = "hello"
print(s[::-1])   

# Q.2 Given the string s = "programming", how would you extract the substring "gram"?
s = "programming"
print(s[3:7])    

# Q.3 How would you count how many times the letter 'a' appears in the string s = "banana"?
s = "banana"
print(s.count('a'))   

# Q.4 Convert the string s = "hello world" to all uppercase letters.
s = "hello world"
print(s.upper())   

# Q.5 Check whether the string s = "hello world" starts with "hello".
s = "hello world"
print(s.startswith("hello"))   

# Q.6 How would you find the first occurrence of the letter 'o' in the string s = "hello world"?
s = "hello world"
print(s.find('o'))  

# Q.7 Split the string s = "apple, banana, cherry" into a list of individual fruits.
s = "apple, banana, cherry"
print(s.split(", "))   

# Q.8 Given the string s = "abc123", how would you check if the string contains only letters and numbers?
s = "abc123"
print(s.isalnum())   

# Q.9 How would you remove all leading and trailing whitespaces from the string s = "  hello  "?
s = "  hello  "
print(s.strip())  

# Q.10 Join the list ["Python", "is", "fun"] into a single string with spaces separating the words.
words = ["Python", "is", "fun"]
print(" ".join(words))  

# Q.11 Given the string s = "Python is awesome and fun", find the length of the longest word.
s = "Python is awesome and fun"
words = s.split()
print(max(len(word) for word in words))   

# Q.12 Replace all occurrences of "apple" with "orange" in the string s = "apple pie and apple juice".
s = "apple pie and apple juice"
print(s.replace("apple", "orange"))  


