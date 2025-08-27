import random

money = 100
lose_count =0
win_count =0

while money >= 5:
    money -= 5
    result= random.choice(["Win", "Lose"])
    if result == "Win":
        win_count += 1
        money += 10
        print("Bạn đã thắng! Bạn được thưởng 10$.", money)
    else:
        lose_count += 1
        print("Bạn đã thua!!!", money)

    if money< 5:
        print("Bạn đã hết tiền để tiếp tục trò chơi!!!")
        break

#Tổng kết kết quả trò chơi
print("\n-_-_-_-_TỔNG KẾT-_-_-_-_")
print("Số lần thắng: ", win_count)
print("Số lần thua", lose_count)
print("Số tiền còn lại: $", money)