def replacePi(s: str) -> str:
    result = []
    i = 0
    n = len(s)
    
    while i < n:
        # Check if "pi" starts at the current index
        if i + 1 < n and s[i] == 'p' and s[i + 1] == 'i':
            result.append("3.14")
            i += 2  # Skip both 'p' and 'i'
        else:
            result.append(s[i])
            i += 1
            
    return "".join(result)

# Take string input from the user
user_input = input("Enter a string: ")

# Call the function and print the result
output = replacePi(user_input)
print("Output:", output)
