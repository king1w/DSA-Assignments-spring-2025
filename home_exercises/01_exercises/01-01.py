def main():
    input_str = input("Give your input in bytes> ")
    try:
        b = int(input_str)
        kbytes = b / (2**10)
        mbytes = b / (2**20)
        gbytes = b / (2**30)
        
        print(f"bytes\t\t {b} B")
        print(f"kilobytes\t {kbytes:.6f} KB")
        print(f"megabytes\t {mbytes:.6f} MB")
        print(f"gigabytes\t {gbytes:.6f} GB")
    except ValueError:
        print("Invalid input! Please enter a valid integer.")

main()
