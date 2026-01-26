

def check_zander_size():
    size = float(input("Enter the length of the zander (cm): "))
    limit = 42
    if size < limit:
        print(f"Release the fish back into the lake.")
        print(f"The fish is {limit - size:.1f} cm below the size limit.")
    else:
        print("The zander meets the size limit.")

def main():
    check_zander_size()
main()