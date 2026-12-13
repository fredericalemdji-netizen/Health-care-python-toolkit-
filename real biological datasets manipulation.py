import numpy as np
rng= np.random.default_rng(45)
# 1. Read the real FASTA file
with open("AY282930.1.fna.txt", "r", encoding="utf-8") as f:
    next(f)  # skip header
    seq = "".join(i.strip() for i in f)

#print(len(seq))

# 2. Diagnosing — convert to array and check what's actually present
seq_arr = np.array(list(seq))
diag, counts = np.unique(seq_arr, return_counts=True)

#print(diag)
#print(counts)

# 3. Cleaning — keep only real bases, not whatever diag happens to contain
valid_bases = np.array(["A", "C", "G", "T"])
mask = np.isin(seq_arr, valid_bases)
clean_seq = seq_arr[mask]
#print(clean_seq.shape[0])

# 4. Integer encoding
bases = {"A": 0, "C": 1, "G": 2, "T": 3}
encoded = np.array([bases[b] for b in clean_seq])
#print(encoded[:10])

# 5. One-hot encoding, vectorized, no loop
enc_seq = np.eye(4)[encoded]
#print(enc_seq, enc_seq.shape)

#6 calculating the GC and AT content
is_gc = (encoded == 1) | (encoded == 2)
res = is_gc.reshape(-1, 661)
is_at = (encoded == 0) | (encoded == 3)
GC_content = (np.sum(is_gc)/encoded.size)*100
res_sum = (np.sum(res, axis = 1)/ res.shape[1])*100


var = np.var(res_sum)
std = np.std(res_sum)

copy = res_sum.copy()
copy[-1] = 60
m = np.std(copy)
print(m)


q = []
for _ in range(101):
	q.append(_)
s = np.linspace(0, 1, 11)
per = np.percentile(res_sum, q)
quan =  np.quantile(res_sum, s)
#print(per, quan)
IQR = per[75] - per[25]
print("the Interquantile range is", IQR)
#print(
#"the mean value is", np.mean(res_sum)
#)

AT_content = (np.sum(is_at)/encoded.size)*100


print(f"the GC content of the DNA mitochondrion of falciparium plasmodium is {GC_content}%, the AT content of the DNA mitochondrion of Plasmodium falciparum is {AT_content}%")

#7 bringing out the reverse complementary strand of the DNA of the motochondrion of plasmodium falciparium


rev_cDNA = (3 - encoded)[::-1]
#print("the reverse complementary DNA is", rev_cDNA[:10])
cdna = 3 - encoded
#print("the DNA is", encoded[:10])
#print(encoded[-10:])


rna_let = np.array(["A", "C", "G", "U" ])
RNA = rna_let[rev_cDNA]
DNA = valid_bases[encoded]
cDNA = valid_bases[cdna]

random_DNA = rng.permutation(encoded)

print("the DNA strand", DNA)
print("the complementary DNA strand", cDNA	)
print("the mRNA strand", RNA)
print(valid_bases[np.argmax(enc_seq, axis = 1)])


codons = RNA[:].reshape(-1, 3)
print(RNA[1:5947].reshape(-1, 3).shape, RNA[2:5948].reshape(-1, 3).shape)
print(codons)
#print(test.shape)

#calculating the mean of the number of nucleotides in other word 
mean = np.mean(enc_seq, axis = 0)
print("the percentage composition of each base", mean*100, "%")
sort = np.sort(res_sum)

#Place holder every base given probability of 0.3 (real model comes later)
log_prob = np.log(mean[encoded])
loga_likelihood = np.sum(log_prob)
weight= np.array([64, 16, 4, 1])
# calculating the k-mers 
def k_mer_count(rand):	
	windows = np.lib.stride_tricks.					sliding_window_view(rand, 4)
	code= np.dot(windows, weight)
	return np.bincount(code, minlength= 256)
	
	
count = [k_mer_count(rng.permutation(encoded)) for _ in range(20000)]
obs= k_mer_count(encoded)
print(obs[0])
print(obs.sum() == 5946, obs[0] == 44)
count_array = np.array(count)
p= np.mean(count_array<= obs, axis=0)
print(p.shape, p[0])
print(np.where(p <= 0.05)[0], np.where(p <= (0.05/256))[0])
print((p <= 0.05).sum())

print(f" the number of k-mer AAAA is {count_array[:10]}, the min and max values of the array {np.min(count_array)} & {np.max(count_array)}, the mean is {np.mean(count_array)}")

# counting k-mers  automatically
r = "".join(DNA)
s = [r[i : i+4] for i in range(len(r) - 3)]
from collections import Counter
top_k_mers = Counter(s).most_common(10)
print(top_k_mers)





print(
f"the sorted values  = {sort}\n"
f"the median value {np.median(res_sum)}\n"
f"the min and max values respectively {np.min(res_sum)} & {np.max(res_sum)}\n"
f"the variance and standard deviation are {var} & {std} respectively"
)
print(log_prob, loga_likelihood) 