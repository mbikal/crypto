def columnar_encrypt(plaintext, keyword):
    # Remove spaces
    plaintext = plaintext.replace(" ", "").upper()
    keyword = keyword.upper()
    
    # Calculate number of rows
    n_cols = len(keyword)
    n_rows = (len(plaintext) + n_cols - 1) // n_cols  # ceil division
    
    # Fill the matrix row-wise
    matrix = []
    k = 0
    for r in range(n_rows):
        row = []
        for c in range(n_cols):
            if k < len(plaintext):
                row.append(plaintext[k])
            else:
                row.append('X')  # fill extra spaces
            k += 1
        matrix.append(row)
    
    # Sort columns by alphabetical order of keyword
    col_order = sorted(list(enumerate(keyword)), key=lambda x: x[1])
    
    # Read columns in order
    ciphertext = ""
    for col_idx, _ in col_order:
        for row in matrix:
            ciphertext += row[col_idx]
    
    return ciphertext

# Example usage
plaintext = "WE ARE DISCOVERED"
keyword = "SECRET"
ciphertext = columnar_encrypt(plaintext, keyword)
print("Ciphertext:", ciphertext)