def main():
    reply = input("Greeting: ").strip().lower()
    print(f"${value(reply)}")


def value(greeting):
    if "hello" in greeting:
        return 0
    elif greeting[:1] == "h" and "hello" not in greeting:
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()


