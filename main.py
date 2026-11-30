class DNASequence:
    def __init__(self, seq_id, sequence):
        self.seq_id = seq_id              # Store ID
        self.sequence = sequence.upper()  # Convert to uppercase

    def is_valid(self):
        if self.sequence == "":           # Check if empty
            return False

        for letter in self.sequence:      # Check each letter
            if letter not in "ACGT":
                return False

        return True                       # Accept valid DNA
    def count_bases(self):
        counts={"A":0,"G":0,"C":0,"T":0}
        for letter in self.sequence:
            counts[letter]+=1
        return counts
    
    def length(self):
        return len(self.sequence)
        
    def GC_percent(self):
        if self.length() == 0:
            return 0.0

        counts = self.count_bases()
        GC = counts["G"] + counts["C"]
        return 100 * GC / self.length()
    def find_pattern(self, pattern):
        pattern = pattern.upper()
        positions = []

        if pattern == "":
            return positions

        for letter in pattern:
            if letter not in "ACGT":
                return positions

        for i in range(len(self.sequence) - len(pattern) + 1):
            if self.sequence[i:i + len(pattern)] == pattern:
                positions.append(i)

        return positions

    def reverse_complement(self):
        complement = {"A": "T", "T": "A", "C": "G", "G": "C"}
        result = ""

        for letter in self.sequence[::-1]:
            result += complement[letter]

        return result
    
class SequenceCollection:
    def __init__(self):
        self.sequences = {}

    def add(self, seq_id, sequence):
        if seq_id in self.sequences:
            return False, "ID already exists."
        new_seq = DNASequence(seq_id, sequence)
        if not new_seq.is_valid():
            return False, "Invalid sequence."
        self.sequences[seq_id] = new_seq
        return True, "Sequence added."
    
    def get(self, seq_id):
        if seq_id in self.sequences:
            return self.sequences[seq_id]
        return None

    def get_stats(self, seq_id):
        seq = self.get(seq_id)
        if seq is None:
            return None
        return {"length": seq.length(),
                "counts": seq.count_bases(),
                "GC_percent": seq.GC_percent(),}
    
    def save_sequences(self):
        with open("sequences.txt", "w") as file:
            for seq_id in self.sequences:
                seq = self.sequences[seq_id]
                file.write(seq_id + "," + seq.sequence + "\n")

    def load_sequences(self):
        try:
            with open("sequences.txt", "r") as file:
                for line in file:
                    seq_id, sequence = line.strip().split(",")
                    self.add(seq_id, sequence)
        except FileNotFoundError:
            print("No saved sequences found.")


    
s1 = DNASequence("seq1", "atgc")
print("Sequence:",s1.sequence)    # expect ATGC
print("Is sequence 1 Valid?:",s1.is_valid()) 
print("Counts:",s1.count_bases()) 
print("Length:",s1.length())

s2 = DNASequence("seq2", "ATXG")
print("Is sequence 2 Valid ? :" ,s2.is_valid())  

s3 = DNASequence("seq3", "")
print(f"The length of sequence 3 is {s3.length()}")

s4= DNASequence("seq4","ATGC")
print("Seq 4 is :", s4.sequence)
print(f"The GC percentage of seq4 is {s4.GC_percent()} %")

s5= DNASequence("seq5","AATT")
print("Seq 5 is :",s5.sequence)
print(f"The GC percentage of seq5 is {s5.GC_percent()} % ")

s6= DNASequence("seq6","GGCC")
print("Seq 6 is:", s6.sequence)
print (f"The GC percentage of seq 6 is {s6.GC_percent()}")

# Feature 6 - Testing

dna = DNASequence("test1", "atgc")

print("Uppercase:", dna.sequence)  # Expected: ATGC
print("Valid:", dna.is_valid())  # Expected: True
print("Length:", dna.length())  # Expected: 4
print("Base counts:", dna.count_bases())
print("GC percentage:", dna.GC_percent())  # Expected: 50.0

# Test invalid and empty sequences
print("Invalid DNA:", DNASequence("test2", "ATXG").is_valid())
print("Empty DNA:", DNASequence("test3", "").is_valid())

# Test pattern searching
dna2 = DNASequence("test4", "AAAA")
print("Pattern positions:", dna2.find_pattern("AA"))

# Test reverse complement
print("Reverse complement:", dna.reverse_complement())

# Test storing and duplicate IDs
collection = SequenceCollection()
print(collection.add("DNA1", "ATGC"))
print(collection.add("DNA1", "GGCC"))

# Test save and load
collection.save_sequences()

new_collection = SequenceCollection()
new_collection.load_sequences()

print("Loaded DNA:", new_collection.get("DNA1").sequence)

#ConsoleMenu

def menu():
    collection = SequenceCollection()

    while True:
        print("\n===== DNA Sequence Analyzer =====")
        print("1. Add DNA sequence")
        print("2. Calculate sequence statistics")
        print("3. Find DNA pattern")
        print("4. Reverse complement")
        print("5. Save sequences")
        print("6. Load sequences")
        print("7. Exit")

        choice = input("Enter your choice: ")

        # Option 1: Add a sequence
        if choice == "1":
            seq_id = input("Enter sequence ID: ")
            sequence = input("Enter DNA sequence: ")
            success, message = collection.add(seq_id, sequence)
            print(message)

        # Option 2: Calculate statistics
        elif choice == "2":
            seq_id = input("Enter sequence ID: ")
            stats = collection.get_stats(seq_id)

            if stats is None:
                print("Sequence not found.")
            else:
                print("Length:", stats["length"])
                print("Base counts:", stats["counts"])
                print("GC percentage:", stats["GC_percent"], "%")

        # Option 3: Find a pattern
        elif choice == "3":
            seq_id = input("Enter sequence ID: ")
            seq = collection.get(seq_id)

            if seq is None:
                print("Sequence not found.")
            else:
                pattern = input("Enter DNA pattern: ")
                print("Pattern positions:", seq.find_pattern(pattern))

        # Option 4: Reverse complement
        elif choice == "4":
            seq_id = input("Enter sequence ID: ")
            seq = collection.get(seq_id)

            if seq is None:
                print("Sequence not found.")
            else:
                print("Reverse complement:", seq.reverse_complement())

        # Option 5: Save sequences
        elif choice == "5":
            collection.save_sequences()
            print("Sequences saved successfully.")

        # Option 6: Load sequences
        elif choice == "6":
            collection.load_sequences()

        # Option 7: Exit
        elif choice == "7":
            print("Goodbye!")
            break

        # Invalid menu choice
        else:
            print("Invalid choice. Please try again.")


menu()




