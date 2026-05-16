Dna = input("Enter DNA sequence:").upper()
a = Dna.count("A")
t = Dna.count("T")
g = Dna.count("G")
C = Dna.count("C")
length = len(Dna)
gc = ((g+C)/length)*100
print("A = ",a)
print("T = ",t)
print("G = ",g)
print("C = ",C) 
print("length = ",length)
print("GC Content = ", gc ,"%")

