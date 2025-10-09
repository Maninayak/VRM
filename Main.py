import numpy as np
import random
import string
import pickle
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


# ---------------------- Helper Functions ----------------------
def generate_random_string(length):
    return ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k=length))


def save_to_file(np_array, filename):
    with open(filename, 'wb') as f:
        pickle.dump(np_array, f)


def load_from_file(filename):
    try:
        with open(filename, 'rb') as f:
            return pickle.load(f)
    except Exception as e:
        messagebox.showerror("Error", f"Error loading file: {e}")
        return np.array([])


# ---------------------- Bucket Generator ----------------------
def generate_bucket():
    try:
        n = int(entry_num.get())
        length = int(entry_length.get())
    except:
        messagebox.showerror("Error", "Please enter valid numbers for count and length")
        return

    filename = filedialog.asksaveasfilename(defaultextension=".pkl", filetypes=[("Pickle files", "*.pkl")])
    if not filename:
        return

    random_strings = [generate_random_string(length) for _ in range(n)]
    np_array = np.array(list(set(random_strings)))
    save_to_file(np_array, filename)

    messagebox.showinfo("Success", f"✅ Bucket generated and saved at:\n{filename}")


# ---------------------- VRM Engine ----------------------
class VRMEngine:
    def __init__(self, bucket_file):
        self.data_bucket = load_from_file(bucket_file)
        if len(self.data_bucket) == 0:
            raise ValueError("❌ Data bucket is empty or invalid!")

        if len(self.data_bucket) < 128:
            raise ValueError("❌ Data bucket must have at least 128 entries!")

        chunk_size = len(self.data_bucket) // 128
        self.chunked_data = np.array_split(self.data_bucket[:chunk_size * 128], 128)

    def encrypt_file(self, input_file, output_file):
        with open(input_file, "rb") as f:
            content = f.read()

        ascii_array = np.frombuffer(content, dtype=np.uint8)
        processed_data = []

        for ascii_code in ascii_array:
            if 0 <= ascii_code <= 127:
                rand_val = np.random.choice(self.chunked_data[ascii_code])
                processed_data.append(rand_val)

        cipher_text = "".join(processed_data)

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(cipher_text)

    def decrypt_file(self, cipher_file, output_file):
        with open(cipher_file, "r", encoding="utf-8") as f:
            cipher_text = f.read()

        chunk_len = len(self.chunked_data[0][0])
        cipher_chunks = [cipher_text[i:i + chunk_len] for i in range(0, len(cipher_text), chunk_len)]
        plain_bytes = bytearray()

        for chunk_str in cipher_chunks:
            for ascii_code, chunk in enumerate(self.chunked_data):
                if chunk_str in chunk:
                    plain_bytes.append(ascii_code)
                    break

        with open(output_file, "wb") as f:
            f.write(plain_bytes)


# ---------------------- GUI Actions ----------------------
def encrypt_action():
    bucket_file = filedialog.askopenfilename(title="Select DataBucket File", filetypes=[("Pickle files", "*.pkl")])
    if not bucket_file: return
    input_file = filedialog.askopenfilename(title="Select File to Encrypt")
    if not input_file: return
    output_file = filedialog.asksaveasfilename(title="Save Cipher File As", defaultextension=".vrm",
                                               filetypes=[("VRM Cipher Files", "*.vrm"), ("Text Files", "*.txt")])
    if not output_file: return

    try:
        vrm = VRMEngine(bucket_file)
        vrm.encrypt_file(input_file, output_file)
        messagebox.showinfo("Success", f"✅ File encrypted and saved at:\n{output_file}")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def decrypt_action():
    bucket_file = filedialog.askopenfilename(title="Select DataBucket File", filetypes=[("Pickle files", "*.pkl")])
    if not bucket_file: return
    cipher_file = filedialog.askopenfilename(title="Select Cipher File",
                                             filetypes=[("VRM Cipher Files", "*.vrm"), ("Text Files", "*.txt")])
    if not cipher_file: return
    output_file = filedialog.asksaveasfilename(title="Save Decrypted File As")
    if not output_file: return

    try:
        vrm = VRMEngine(bucket_file)
        vrm.decrypt_file(cipher_file, output_file)
        messagebox.showinfo("Success", f"✅ File decrypted and saved at:\n{output_file}")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------------- MAIN GUI ----------------------
root = tk.Tk()
root.title("🔐 VRM - Value Replacing Mechanism")
root.geometry("600x450")
root.configure(bg="#f7f9fc")

# Use Segoe UI for modern look
font_title = ("Segoe UI", 18, "bold")
font_label = ("Segoe UI", 11)
font_button = ("Segoe UI", 11, "bold")

style = ttk.Style()
style.theme_use("clam")

# Title Banner
banner = tk.Label(root, text="VRM - Value Replacing Mechanism", font=font_title,
                  bg="#34495e", fg="white", pady=15)
banner.pack(fill="x")

# Bucket Generator Frame
frame_bucket = tk.LabelFrame(root, text="📦 Generate Data Bucket", padx=15, pady=15, bg="white", fg="black",
                             font=("Segoe UI", 11, "bold"))
frame_bucket.pack(fill="x", padx=20, pady=15)

tk.Label(frame_bucket, text="Number of Strings:", bg="white", font=font_label).grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_num = tk.Entry(frame_bucket, width=15, font=font_label)
entry_num.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame_bucket, text="Length of Strings:", bg="white", font=font_label).grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_length = tk.Entry(frame_bucket, width=15, font=font_label)
entry_length.grid(row=1, column=1, padx=10, pady=5)

btn_generate = tk.Button(frame_bucket, text="⚙️ Generate Bucket", command=generate_bucket,
                         bg="#2980b9", fg="white", font=font_button, relief="flat", padx=10, pady=6)
btn_generate.grid(row=2, column=0, columnspan=2, pady=15)

# Encrypt / Decrypt Frame
frame_actions = tk.LabelFrame(root, text="🔒 Encrypt / Decrypt", padx=20, pady=20, bg="white", fg="black",
                              font=("Segoe UI", 11, "bold"))
frame_actions.pack(fill="x", padx=20, pady=10)

btn_encrypt = tk.Button(frame_actions, text="🔐 Encrypt File", command=encrypt_action,
                        bg="#27ae60", fg="white", font=font_button, relief="flat", width=20, pady=6)
btn_encrypt.pack(pady=10)

btn_decrypt = tk.Button(frame_actions, text="🔓 Decrypt File", command=decrypt_action,
                        bg="#c0392b", fg="white", font=font_button, relief="flat", width=20, pady=6)
btn_decrypt.pack(pady=10)

# Footer
footer = tk.Label(root, text="Developed with ❤️ using Python & Tkinter", font=("Segoe UI", 9),
                  bg="#f7f9fc", fg="gray")
footer.pack(side="bottom", pady=10)

# Run App
root.mainloop()
