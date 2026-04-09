import re

def read_file(filepate):
    with open (filepate) as file:
        return file.read()
    
def extract_phone_number(txt):
    number_pattern = r'(\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4})'
    return re.findall(number_pattern,txt)

def extract_email(txt):
    email_pattern = r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9]+\[a-zA-Z]{2}\b'
    return re.findall(email_pattern,txt)
def main():
    text = read_file('sample.txt')
    number = extract_phone_number(text)
    email = extract_email(text)
    print("Emails found")
    for emails in email:
        print(f"-{emails}")

    print("Phone Number found")
    for numbers in number:
        print(f"-{numbers}") 
if __name__ == "__main__":
    main()

