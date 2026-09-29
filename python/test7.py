seq = 'ATGATAAATT'
GC_counter = 0
len_seq = 0
for base in seq:
    len_seq += 1
    
    if base in 'GC':
       GC_counter += 1
       print(GC_counter)
print
print(GC_counter/len_seq)
