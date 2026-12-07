
import re
import os

print("====================================")
print("       EMAIL EXTRACTION TOOL")
print("====================================")

# Check whether input file exists
input_file = "emails.txt"
output_file = "extracted_emails.txt"

if os.path.exists(input_file):

    # Read text file
    with open(input_file, "r") as file:
        content = file.read()

    # Extract email addresses
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, content)

    # Remove duplicate emails
    unique_emails = list(set(emails))

    print("\nExtracted Email Addresses:")

    if unique_emails:
        for email in unique_emails:
            print("-", email)

        # Save emails into output file
        with open(output_file, "w") as file:
            for email in unique_emails:
                file.write(email + "\n")

        print("\nTotal Emails Found:", len(unique_emails))
        print("Emails saved successfully!")
        print("Output File:", output_file)

    else:
        print("No email addresses found.")

else:
    print("Input file not found!")

print("\n====================================")
print("       PROGRAM COMPLETED")
print("====================================")
