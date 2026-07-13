# Chương trình chào hỏi đơn giản
print("🌟 Chào mừng bạn đến với Raspberry Pi OS ảo!")

ten = input("Bạn tên là gì? ")

print(f"Xin chào {ten}! Rất vui được gặp bạn trên máy ảo.")

# In ra một bảng tính đơn giản
print("\n=== Bảng cửu chương 9 ===")
for i in range(1, 11):
    print(f"9 x {i} = {9*i}")

# Vẽ hình đơn giản bằng ký tự
print("\nVẽ một cái tam giác:")
for i in range(1, 6):
    print(" " * (5 - i) + "★" * (i * 2 - 1))