import random
import string

def generate_password(length=12):
    #Define character sets
    letters= string.ascii_letters
    digits=string.digits
    symbols=string.punctuation
    
    #Combine all characters
    all_chars= letters + digits + symbols
    
    #Ensure password has at least one of each type
    password =[
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]
    
    #Fill the rest with random choices
    password += random.choices(all_chars, k=length - 3)
    
    #Shuffle to avoid predictable order
    random.shuffle(password)
    
    return " ".join(password)

#Example usage
print(generate_password(16))