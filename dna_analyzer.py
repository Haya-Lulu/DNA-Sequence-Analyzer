import tkinter as tk
from tkinter import ttk, messagebox


def analyze_dna():
    # Get the DNA sequence and remove spaces
    dna = sequence_entry.get().upper().replace(" ", "")

    # Check that the input is valid
    if not dna:
        messagebox.showerror("Error", "Please enter a DNA sequence.")
        return

    if any(base not in "ATCG" for base in dna):
        messagebox.showerror(
            "Invalid Sequence",
            "DNA sequences can only contain A, T, C, and G."
        )
        return

    # Calculate sequence length and nucleotide counts
    length = len(dna)
    a_count = dna.count("A")
    t_count = dna.count("T")
    c_count = dna.count("C")
    g_count = dna.count("G")

    # Calculate GC content
    gc_content = ((g_count + c_count) / length) * 100

    # Generate RNA sequence
    rna = dna.replace("T", "U")

    # Generate reverse DNA sequence
    reverse_dna = dna[::-1]

    # Generate complementary DNA sequence
    complement_table = str.maketrans("ATCG", "TAGC")
    complement = dna.translate(complement_table)

    # Generate reverse-complement DNA sequence
    reverse_complement = complement[::-1]

    # Display results
    results = (
        f"DNA Sequence: {dna}\n"
        f"{'=' * 45}\n\n"
        f"Sequence Length: {length}\n\n"
        f"Nucleotide Counts:\n"
        f"A: {a_count}\n"
        f"T: {t_count}\n"
        f"C: {c_count}\n"
        f"G: {g_count}\n\n"
        f"RNA Sequence: {rna}\n\n"
        f"GC Content: {gc_content:.2f}%\n\n"
        f"Reverse DNA: {reverse_dna}\n\n"
        f"Complementary DNA: {complement}\n\n"
        f"Reverse Complement: {reverse_complement}"
    )

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, results)
    output_box.config(state="disabled")


# Create the main application window
root = tk.Tk()
root.title("DNA Sequence Analyzer")
root.geometry("700x620")
root.minsize(500, 500)

# Main heading
title_label = ttk.Label(
    root,
    text="DNA Sequence Analyzer",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=(20, 15))

# Input instructions
instruction_label = ttk.Label(
    root,
    text="Enter a DNA sequence (A, T, C, G):",
    font=("Arial", 12)
)
instruction_label.pack(pady=5)

# DNA input field
sequence_entry = ttk.Entry(root, font=("Arial", 13), width=55)
sequence_entry.pack(padx=20, pady=10, ipady=6)

# Analyze button
analyze_button = ttk.Button(
    root,
    text="Analyze DNA",
    command=analyze_dna
)
analyze_button.pack(pady=10)

# Results heading
results_label = ttk.Label(
    root,
    text="Analysis Results",
    font=("Arial", 14, "bold")
)
results_label.pack(pady=(15, 5))

# Results display area
output_frame = ttk.Frame(root)
output_frame.pack(fill="both", expand=True, padx=20, pady=(5, 20))

scrollbar = ttk.Scrollbar(output_frame)
scrollbar.pack(side="right", fill="y")

output_box = tk.Text(
    output_frame,
    font=("Courier New", 11),
    wrap="word",
    yscrollcommand=scrollbar.set,
    padx=10,
    pady=10
)
output_box.pack(side="left", fill="both", expand=True)

scrollbar.config(command=output_box.yview)
output_box.config(state="disabled")

# Start the application
root.mainloop()
