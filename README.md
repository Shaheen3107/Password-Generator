# Password Generator

A Python program to generate strong, random passwords with uppercase letters, lowercase letters, digits, and special characters. Users can specify the password length and generate multiple passwords at once.

## Features

- Generates secure passwords.
- Ensures at least one uppercase letter, lowercase letter, digit, and special character.
- User-defined password length.
- Generate multiple passwords at once.

## How to Use

1. Run the program (`password_generator.py`) in VS Code or terminal:  
      python password_generator.py

2. Enter the desired password length.  
3. Enter how many passwords you want to generate.  
4. The program will display the generated passwords.

## Example Output

Enter the password length: 12
How many passwords to generate: 3

Generated Passwords:
A1b@kL9$hPq!
5M!a3dG#pT2q
H7!kL2r#bZ9u

## How It Works

- Picks one character from each category:  
  - Uppercase letters  
  - Lowercase letters  
  - Digits  
  - Special characters (`!@#$%^&*()`)  
- Fills the remaining password length with random characters from all categories.  
- Shuffles the characters to make the password fully random.  
- Returns the password as a string.

## License

This project is free and open-source.
