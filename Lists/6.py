# Capitalize a sentence without using the title function, Make your custom logic 


sample = ' today has been a great day for me '

print(sample.split())

L = []

for i in sample.split():
    print(i.capitalize())
    L.append(i.capitalize())

print(L)
print(" ".join(L))