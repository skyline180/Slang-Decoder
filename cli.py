from slang_decoder import (
    decode_slang,
    autocomplete_slang,
    fuzzy_decode_slang
)


def main():
    print("🧠 Slang Decoder")
    print("----------------")

    while True:
        print("\nOptions:")
        print("1. Decode slang")
        print("2. Autocomplete")
        print("3. Fuzzy search")
        print("4. Exit")

        choice = input("\nSelect: ").strip()

        if choice == "1":
            word = input("Enter slang: ")
            print("\nResult:")
            print(decode_slang(word))

        elif choice == "2":
            prefix = input("Enter prefix: ")
            results = autocomplete_slang(prefix)

            if results:
                for k, v in results.items():
                    print(f"{k}: {v}")
            else:
                print("No matches found.")

        elif choice == "3":
            word = input("Enter slang (typos allowed): ")
            results = fuzzy_decode_slang(word)

            if results:
                for k, v in results.items():
                    print(f"{k}: {v}")
            else:
                print("No close matches found.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()