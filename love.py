## I am creating a love page for my fan.

# In this section , I am going to define a function that allows user to show love to others

def show_love(name):
    """
    This function takes a name as input and returns a message expressing love for that person.
    
    Parameters:
    name (str): The name of the person to show love to.
    
    Returns:
    str: A message expressing love for the specified person.
    """
    return f"Sending lots of love to {name}! 💖"
name = input("Enter the name of the person you want to show love to: ")

# Call the function and print the love message
love_message = show_love(name)
print(love_message)



