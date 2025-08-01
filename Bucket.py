import numpy as np
import random
import string
import os
import pickle


# Function to generate a random string of a specified length
def generate_random_string(length):
    return ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k=length))


# Function to save numpy array to file
def save_to_file(np_array, filename):
    with open(filename, 'wb') as f:
        pickle.dump(np_array, f)

    print(f"Data saved to {filename}")


# Function to load numpy array from file
def load_from_file(filename):
    try:
        with open(filename, 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        print(f"File {filename} not found.")
        return np.array([])  # Return an empty array if the file does not exist
    except Exception as e:
        print("Error loading file:", str(e))
        return np.array([])


# Main function to generate and store random strings in a numpy array
def generate_random_strings():
    print("\n\n --------------------- DataBucket Generator --------------------- ")
    n = int(input("Enter the number of random strings to generate: "))
    length = int(input("Enter the length of each string: "))
    filename = input("Enter the filename to save the data: ")

    random_strings = [generate_random_string(length) for _ in range(n)]
    np_array = np.array(list(set(random_strings)))  # Remove duplicates
    #print(f"The original data: {np_array}")

    save_to_file(np_array, filename)
    #print(f"Generated and saved {len(np_array)} unique random strings.")

    # Load the saved data
    loaded_data = load_from_file(filename)
    #print("Loaded Data:", loaded_data)

    print("\n\n------------------ File Successfully ----------------\n\n")




# Run the program
generate_random_strings()
