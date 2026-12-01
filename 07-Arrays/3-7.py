array = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
count = 0
extra_v = ''
max = ''

while count < len(array):
    if len(array[count]) > len(extra_v) and len(array[count]) > len(max):
        max = array[count]
    extra_v = array[count]
    count += 1

print(max) 
