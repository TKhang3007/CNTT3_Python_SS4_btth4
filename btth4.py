lucky_number = 36
oversimplify = 5

print("--- TRÒ CHƠI ĐOÁN SỐ MAY MẮN ---")
print(f"Bạn có {oversimplify} lượt để đoán đúng mã số bí ẩn!")

for turn in range(1, oversimplify + 1):
    guess = int(input(f"\nLượt đoán {turn} - Nhập số của bạn: "))

    if guess == lucky_number:
        print("Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        print("--- TRÒ CHƠI KẾT THÚC ---")
        break
    elif guess < lucky_number:
        print("Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
    else:
        print("Gợi ý: Số của bạn lớn hơn mã số may mắn!")

    if turn == oversimplify:
        print("\nRất tiếc! Bạn đã hết lượt đoán.")
        print("--- TRÒ CHƠI KẾT THÚC ---")