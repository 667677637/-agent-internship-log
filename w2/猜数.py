import random


def main():
    target = random.randint(1, 100)
    attempts = 0
    print("我已经想好了一个 1—100 的整数，来猜吧！")

    while True:
        guess = input("请输入你猜的数字（输入 q 退出）：").strip()

        if guess.lower() == "q":
            print(f"已退出，答案是 {target}")
            break

        try:
            guess = int(guess)
        except ValueError:
            print("请输入 1—100 的整数。")
            continue

        if guess < 1 or guess > 100:
            print("超出范围了，请输入 1—100 的整数。")
            continue

        attempts += 1

        if guess < target:
            print("小了，再试试。")
        elif guess > target:
            print("大了，再试试。")
        else:
            print(f"猜对了！答案就是 {target}，你一共猜了 {attempts} 次。")
            break


if __name__ == "__main__":
    main()