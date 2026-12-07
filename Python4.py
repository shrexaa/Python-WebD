<<<<<<< HEAD
s = "A futures contract is a derivatives but the futures exchange doesn't call them derivatives they call them futures"
s = s.lower() #lowercase the string to make it case-insensitive
d = {} #creating an empty dictionary to store the word count
for i in s.split(): #splitting the string into words and iterating through each word
    if i in d: #checking if the word is already in the dictionary
        d[i] += 1 #incrementing the count of the word by 1 if it is already in the dictionary
    else: 
        d[i] = 1 #adding the word to the dictionary with a count of 1 if it is not already in the dictionary
=======
s = "A futures contract is a derivatives but the futures exchange doesn't call them derivatives they call them futures"
s = s.lower() #lowercase the string to make it case-insensitive
d = {} #creating an empty dictionary to store the word count
for i in s.split(): #splitting the string into words and iterating through each word
    if i in d: #checking if the word is already in the dictionary
        d[i] += 1 #incrementing the count of the word by 1 if it is already in the dictionary
    else: 
        d[i] = 1 #adding the word to the dictionary with a count of 1 if it is not already in the dictionary
>>>>>>> febf9e66becc692f7b5869b12f6c47cfb010037b
print(d)