# Tại sao văng lỗi AttributeError ở dòng in đầu tiên?

# Giải thích: Lỗi này xảy ra vì đối tượng w1 (thuộc lớp Warrior) không hề có thuộc tính name. Khi lớp Warrior định nghĩa lại hàm __init__, nó đã "ghi đè" (override) hoàn toàn hàm khởi tạo của lớp cha Character. Do lập trình viên không gọi hàm khởi tạo của lớp cha, các thuộc tính name, hp, và attack_power không bao giờ được tạo ra trong bộ nhớ.

# Cú pháp thiếu: Lập trình viên đã thiếu cú pháp super().__init__(name, hp, attack_power) bên trong hàm __init__ của lớp Warrior.

# Cách gọi hàm khởi tạo của lớp cha không dùng super()?

# Mặc dù không được khuyến khích trong Python hiện đại, bạn vẫn có thể gọi trực tiếp hàm khởi tạo của lớp cha thông qua tên lớp và truyền rõ từ khóa self vào:

# Cú pháp: Character.__init__(self, name, hp, attack_power)

# Giả sử Lỗi 1 đã sửa, dòng if w1 > w2: sẽ văng lỗi gì? Tại sao?

# Tên lỗi (Exception): Console sẽ in ra lỗi TypeError: '>' not supported between instances of 'Warrior' and 'Warrior'.

# Nguyên nhân: Dấu > mặc định chỉ hoạt động với các kiểu dữ liệu nguyên thủy (như số nguyên int, số thực float, chuỗi str). Trình biên dịch Python không đủ thông minh để tự đoán xem bạn muốn so sánh 2 đối tượng Warrior dựa trên tiêu chí nào (Máu? Sát thương cơ bản? Hay sức mạnh tổng?). Do đó, nó sẽ từ chối thực hiện phép tính và văng lỗi.

# Khai báo "Dunder method" nào để giải quyết?

# Để nạp chồng toán tử lớn hơn (>), bạn cần khai báo Magic method có tên là __gt__ (viết tắt của greater than).

# Hàm này nhận vào 2 tham số:

# self: Đại diện cho đối tượng nằm bên trái dấu >.

# other: Đại diện cho đối tượng nằm bên phải dấu >

class Character:
    def __init__(self,name,hp,attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
class Warrior(Character):
    def __init__(self,name,hp,attack_power,bonus_armor):
        super() .__init__(name,hp,attack_power)
        self.bonus_armor = bonus_armor
    
    def get_total_power(self):
        return self.attack_power + self.bonus_armor
    def __gt__(self, other):
       
        return self.get_total_power() > other.get_total_power()



w1 = Warrior("Arthur", 1000, 150, 50)  
w2 = Warrior("Lancelot", 900, 180, 10) 


print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!") 