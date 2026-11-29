# 5. File Size Converter
# A system gives file size as a string: size_bytes = "5368709120". 
# Convert it to a number, then calculate its size in KB, MB and GB (1 KB = 1024 bytes). Print all three.

size_bytes = "5368709120"
size_bytes = int(size_bytes)
kb_1 = 1024

size_in_kb = 5368709120 /1024
print("size_in_kb :",size_in_kb)
size_in_mb = size_in_kb / 1024
print("size_in_mb :",size_in_mb)
size_in_gb = size_in_mb / 1024
print("size_in_gb: ",size_in_gb)

 






