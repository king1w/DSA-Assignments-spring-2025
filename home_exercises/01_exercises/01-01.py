def main():
    input_str = input("give your input in bytes")
    b = int(input_str)
    kbytes = b/(2**10)
    mbytes = b/(2**20)
    gbytes = b/(2**30)
    print(f"bytes \t\t {b} B")
    print(f"kilobytes\t {(kbytes)}:.6f")