def rename_rodeo_columns(columns):
    new_columns = []
    for col in columns:
        # 1. lowercase
        col = col.lower()
        # 2. replace spaces with underscores
        col = col.replace(" ", "_")
        # 3. remove trailing "_data" if present
        if col.endswith("_data"):
            col = col[:-5]  # remove last 5 characters
        new_columns.append(col)
    return new_columns


if __name__ == "__main__":
    # Create a list of example original column names
    original = [
        "Participant Count Data",
        "Rodeo Clown Count",
        "Hats Visible",
        "Cost Data",
    ]

    # Get the corrected column names
    corrected = rename_rodeo_columns(original)

    # Print a table to compare original and corrected names
    print("Original                  Corrected")
    print("--------                  ---------")
    for o, c in zip(original, corrected):
        print(f"{o:<25} {c:<25}")
