#File Read and Write challenge
#first create the file(properties.txt) for it to exist

with open("properties.txt", "w") as file:
    file.write("This is a test line.\nit is a good text file.\nLearning Python opens many opportunities.\n")

#open file
with open("properties.txt","r") as file:
    data=file.read()
    
#modify file making text upper case
modified_content= data.upper()

#write on the file
with open("properties.txt","w") as file:
    file.write("Modified file content to upper case:\n")
    file.write(modified_content)

    print("Success! The file 'properties.txt' has been created.")

# Error Handling Lab 

filename = input("Enter the filename you want to open: ")

try:
    with open(filename, "r") as f:
        content = f.read()
        print("\nFile Content:\n")
        print(content)

except FileNotFoundError:
    print("❌ Error: The file does not exist.")
    
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
   
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
