import random

while True:
    number = random.randint(1, 100)
    attempts = 0

    print("\n🎮 নতুন Game শুরু!")
    print("1 থেকে 100 এর মধ্যে সংখ্যা guess করো")

    while True:
        try:
            user_input = input("তোমার guess: ").strip()

            guess = int(user_input)
            attempts += 1

            if guess < number:
                print("📉 Too low!")
            elif guess > number:
                print("📈 Too high!")
            else:
                print(f"🎉 Correct! তুমি {attempts} বার চেষ্টা করেছো")
                break

        except ValueError:
            print("⚠ শুধু valid number দাও!")

    choice = input("\n🔁 আবার খেলবে? (yes/no): ").strip().lower()

    if choice != "yes":
        print("👋 Game Over")
        break
