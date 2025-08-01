import numpy as np
import pickle
import random

class CharHandler:
    def __init__(self,data_array, input_string: str):
        # Create two empty numpy arrays
        self.processed_data = np.empty((0,), dtype=object)
        self.ascii_array = np.empty((0,), dtype=int)

        def file(self):
            try:
                    with open(data_array, 'rb') as f:
                         return pickle.load(f)
            except FileNotFoundError:
                    print(f"File {data_array} not found.")
                    return np.array([])  # Return an empty array if the file does not exist
            except Exception as e:
                    print("Error loading file:", str(e))
                    return np.array([])

        data_b=file(self)
        #print(f"this is data_b===================={data_b}")
        # Divide the data_array into 128 equal parts
        data_bucket_Length=len(data_b)
        range_length = data_bucket_Length // 128

        #chunck
        self.chunked_data = np.array_split(data_b, range_length)
        #print(f"this is  77----{self.chunked_data[77]}")


        # Convert input_string characters to ASCII values and store in ascii_array
        self.ascii_array = np.array([ord(char) for char in input_string], dtype=int)
        #ascii_values = np.array([ord(char) for char in input_string], dtype=int)



        print(f"this is asciii------------{self.ascii_array}")

        for i in self.ascii_array:

                if i == 32:
                    self.random_value = np.random.choice(self.chunked_data[0])
                    self.processed_data = np.append(self.processed_data, self.random_value)

                elif i == 33:
                    self.random_value = np.random.choice(self.chunked_data[1])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 34:
                    self.random_value = np.random.choice(self.chunked_data[2])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 35:
                    self.random_value = np.random.choice(self.chunked_data[3])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 36:
                    self.random_value = np.random.choice(self.chunked_data[4])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 37:
                    self.random_value = np.random.choice(self.chunked_data[5])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 38:
                    self.random_value = np.random.choice(self.chunked_data[6])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 39:
                    self.random_value = np.random.choice(self.chunked_data[7])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 40:
                    self.random_value = np.random.choice(self.chunked_data[8])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 41:
                    self.random_value = np.random.choice(self.chunked_data[9])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 42:
                    self.random_value = np.random.choice(self.chunked_data[10])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 43:
                    self.random_value = np.random.choice(self.chunked_data[11])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 44:
                    self.random_value = np.random.choice(self.chunked_data[12])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 45:
                    self.random_value = np.random.choice(self.chunked_data[13])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 46:
                    self.random_value = np.random.choice(self.chunked_data[14])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 47:
                    self.random_value = np.random.choice(self.chunked_data[15])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 48:
                    self.random_value = np.random.choice(self.chunked_data[16])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 49:
                    self.random_value = np.random.choice(self.chunked_data[17])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 50:
                    self.random_value = np.random.choice(self.chunked_data[18])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 51:
                    self.random_value = np.random.choice(self.chunked_data[19])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 52:
                    self.random_value = np.random.choice(self.chunked_data[20])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 53:
                    self.random_value = np.random.choice(self.chunked_data[21])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 54:
                    self.random_value = np.random.choice(self.chunked_data[22])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 55:
                    self.random_value = np.random.choice(self.chunked_data[23])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 56:
                    self.random_value = np.random.choice(self.chunked_data[24])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 57:
                    self.random_value = np.random.choice(self.chunked_data[25])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 58:
                    self.random_value = np.random.choice(self.chunked_data[26])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 59:
                    self.random_value = np.random.choice(self.chunked_data[27])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 60:
                    self.random_value = np.random.choice(self.chunked_data[28])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 61:
                    self.random_value = np.random.choice(self.chunked_data[29])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 62:
                    self.random_value = np.random.choice(self.chunked_data[30])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 63:
                    self.random_value = np.random.choice(self.chunked_data[31])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 64:
                    self.random_value = np.random.choice(self.chunked_data[32])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 65:
                    self.random_value = np.random.choice(self.chunked_data[33])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 66:
                    self.random_value = np.random.choice(self.chunked_data[34])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 67:
                    self.random_value = np.random.choice(self.chunked_data[35])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 68:
                    self.random_value = np.random.choice(self.chunked_data[36])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 69:
                    self.random_value = np.random.choice(self.chunked_data[37])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 70:
                    self.random_value = np.random.choice(self.chunked_data[38])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 71:
                    self.random_value = np.random.choice(self.chunked_data[39])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 72:
                    self.random_value = np.random.choice(self.chunked_data[40])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 73:
                    self.random_value = np.random.choice(self.chunked_data[41])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 74:
                    self.random_value = np.random.choice(self.chunked_data[42])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 75:
                    self.random_value = np.random.choice(self.chunked_data[43])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 76:
                    self.random_value = np.random.choice(self.chunked_data[44])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 77:
                    self.random_value = np.random.choice(self.chunked_data[45])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 78:
                    self.random_value = np.random.choice(self.chunked_data[46])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 79:
                    self.random_value = np.random.choice(self.chunked_data[47])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 80:
                    self.random_value = np.random.choice(self.chunked_data[48])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 81:
                    self.random_value = np.random.choice(self.chunked_data[49])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 82:
                    self.random_value = np.random.choice(self.chunked_data[50])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 83:
                    self.random_value = np.random.choice(self.chunked_data[51])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 84:
                    self.random_value = np.random.choice(self.chunked_data[52])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 85:
                    self.random_value = np.random.choice(self.chunked_data[53])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 86:
                    self.random_value = np.random.choice(self.chunked_data[54])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 87:
                    self.random_value = np.random.choice(self.chunked_data[55])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 88:
                    self.random_value = np.random.choice(self.chunked_data[56])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 89:
                    self.random_value = np.random.choice(self.chunked_data[57])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 90:
                    self.random_value = np.random.choice(self.chunked_data[58])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 91:
                    self.random_value = np.random.choice(self.chunked_data[59])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 92:
                    self.random_value = np.random.choice(self.chunked_data[60])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 93:
                    self.random_value = np.random.choice(self.chunked_data[61])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 94:
                    self.random_value = np.random.choice(self.chunked_data[62])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 95:
                    self.random_value = np.random.choice(self.chunked_data[63])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 96:
                    self.random_value = np.random.choice(self.chunked_data[64])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 97:
                    self.random_value = np.random.choice(self.chunked_data[65])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 98:
                    self.random_value = np.random.choice(self.chunked_data[66])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 99:
                    self.random_value = np.random.choice(self.chunked_data[67])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 100:
                    self.random_value = np.random.choice(self.chunked_data[68])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 101:
                    self.random_value = np.random.choice(self.chunked_data[69])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 102:
                    self.random_value = np.random.choice(self.chunked_data[70])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 103:
                    self.random_value = np.random.choice(self.chunked_data[71])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 104:
                    self.random_value = np.random.choice(self.chunked_data[72])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 105:
                    self.random_value = np.random.choice(self.chunked_data[73])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 106:
                    self.random_value = np.random.choice(self.chunked_data[74])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 107:
                    self.random_value = np.random.choice(self.chunked_data[75])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 108:
                    self.random_value = np.random.choice(self.chunked_data[76])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 109:
                    self.random_value = np.random.choice(self.chunked_data[77])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 110:
                    self.random_value = np.random.choice(self.chunked_data[78])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 111:
                    self.random_value = np.random.choice(self.chunked_data[79])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 112:
                    self.random_value = np.random.choice(self.chunked_data[80])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 113:
                    self.random_value = np.random.choice(self.chunked_data[81])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 114:
                    self.random_value = np.random.choice(self.chunked_data[82])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 115:
                    self.random_value = np.random.choice(self.chunked_data[83])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 116:
                    self.random_value = np.random.choice(self.chunked_data[84])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 117:
                    self.random_value = np.random.choice(self.chunked_data[85])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 118:
                    self.random_value = np.random.choice(self.chunked_data[86])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 119:
                    self.random_value = np.random.choice(self.chunked_data[87])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 120:
                    self.random_value = np.random.choice(self.chunked_data[88])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 121:
                    self.random_value = np.random.choice(self.chunked_data[89])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 122:
                    self.random_value = np.random.choice(self.chunked_data[90])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 123:
                    self.random_value = np.random.choice(self.chunked_data[91])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 124:
                    self.random_value = np.random.choice(self.chunked_data[92])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 125:
                    self.random_value = np.random.choice(self.chunked_data[93])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 126:
                    self.random_value = np.random.choice(self.chunked_data[94])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 127:
                    self.random_value = np.random.choice(self.chunked_data[95])
                    self.processed_data = np.append(self.processed_data, self.random_value)

                #from 0 t0 32 ascii
                elif i == 0:
                    self.random_value = np.random.choice(self.chunked_data[96])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 1:
                    self.random_value = np.random.choice(self.chunked_data[97])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 2:
                    self.random_value = np.random.choice(self.chunked_data[98])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 3:
                    self.random_value = np.random.choice(self.chunked_data[99])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 4:
                    self.random_value = np.random.choice(self.chunked_data[100])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 5:
                    self.random_value = np.random.choice(self.chunked_data[101])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 6:
                    self.random_value = np.random.choice(self.chunked_data[102])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 7:
                    self.random_value = np.random.choice(self.chunked_data[103])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 8:
                    self.random_value = np.random.choice(self.chunked_data[104])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 9:
                    self.random_value = np.random.choice(self.chunked_data[105])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 10:
                    self.random_value = np.random.choice(self.chunked_data[106])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 11:
                    self.random_value = np.random.choice(self.chunked_data[107])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 12:
                    self.random_value = np.random.choice(self.chunked_data[108])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 13:
                    self.random_value = np.random.choice(self.chunked_data[109])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 14:
                    self.random_value = np.random.choice(self.chunked_data[110])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 15:
                    self.random_value = np.random.choice(self.chunked_data[111])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 16:
                    self.random_value = np.random.choice(self.chunked_data[112])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 17:
                    self.random_value = np.random.choice(self.chunked_data[113])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 18:
                    self.random_value = np.random.choice(self.chunked_data[114])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 19:
                    self.random_value = np.random.choice(self.chunked_data[115])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 20:
                    self.random_value = np.random.choice(self.chunked_data[116])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 21:
                    self.random_value = np.random.choice(self.chunked_data[117])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 22:
                    self.random_value = np.random.choice(self.chunked_data[118])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 23:
                    self.random_value = np.random.choice(self.chunked_data[119])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 24:
                    self.random_value = np.random.choice(self.chunked_data[120])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 25:
                    self.random_value = np.random.choice(self.chunked_data[121])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 26:
                    self.random_value = np.random.choice(self.chunked_data[122])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 27:
                    self.random_value = np.random.choice(self.chunked_data[123])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 28:
                    self.random_value = np.random.choice(self.chunked_data[124])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 29:
                    self.random_value = np.random.choice(self.chunked_data[125])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 30:
                    self.random_value = np.random.choice(self.chunked_data[126])
                    self.processed_data = np.append(self.processed_data, self.random_value)
                elif i == 31:
                    self.random_value = np.random.choice(self.chunked_data[127])
                    self.processed_data = np.append(self.processed_data, self.random_value)

                else:
                    print("unnkow value")







        #print(f"this is self-----------{self.processed_data}")
        # Convert array to single string
        result_string = ''.join(self.processed_data)
        print(f"\n\n{result_string}\n")




print("\n\n -------------------- VRM Encrypt Engine -------------------- \n\n")
a=input("Enter The DataBucket File  ")
b=input("Enter the Plain Text   ")
print("\n\n ------------------- The Cipher Text For Given Plain Text --------------------")
obj=CharHandler(a,b)


