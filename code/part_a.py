import sys
sys.path.insert(0, ".")


from helpers import load_csv, fmt




def make_fingerprint():
    """Count the rows and add up the columns named in the brief."""
    df = load_csv("data/orders_raw.csv")
    return [
        f"orders_raw.csv rows = {len(df)}",
        f"sum of items = {df['items'].sum()}",
        f"sum of store_id = {df['store_id'].sum()}",
    ]




# Write your Part A cleaning function here.




if __name__ == "__main__":
    lines = make_fingerprint()
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
