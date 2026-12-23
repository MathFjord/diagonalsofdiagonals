def build_difference_table(f, N):
    """
    Build the difference table for f over n = 0, 1, ..., N-1.
    Returns a list of rows (each row is a list of numbers).
    """
    values = [f(i) for i in range(N)]
    table = [values]
    
    while len(values) > 1:
        values = [values[i+1] - values[i] for i in range(len(values)-1)]
        table.append(values)
    
    return table


def print_table(table):
    """
    Print the difference table with aligned straight columns
    and proper triangular indentation.
    """
    max_len = len(table[0])
    padded = [row + [""] * (max_len - len(row)) for row in table]
    
    # Compute column width
    width = max(len(str(item)) for row in padded for item in row)
    
    for i, row in enumerate(padded):
        indent = " " * ((width + 1) * i)
        row_str = " ".join(f"{str(item):>{width}}" for item in row)
        print(indent + row_str)
        

def diagonals_of_diagonals(f, depth=1, N=10):
    """
    Compute diagonals of diagonals.
    Prints each table and returns both diagonals and full tables.
    """
    diagonals = []
    tables = []
    current_f = f
    
    for d in range(depth):
        print(f"\n=== Level {d+1} Difference Table ===")
        table = build_difference_table(current_f, N)
        print_table(table)
        
        tables.append(table)
        
        # Pull leftmost diagonal
        diagonal = [row[0] for row in table if row]
        diagonals.append(diagonal)
        
        # Define new function from this diagonal
        current_f = lambda k, diag=diagonal: diag[k] if k < len(diag) else None
        N = len(diagonal)
    
    return diagonals, tables

# Example usage:

f = lambda n: 4**n * n**5
diags, tables = diagonals_of_diagonals(f, depth=4, N=10)

print("\n=== Collected diagonals ===")
for i, diag in enumerate(diags, start=1):
    print(f"Level {i} diagonal:", diag)

