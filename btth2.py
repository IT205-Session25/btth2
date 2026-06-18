from abc import ABC, abstractmethod

class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5
    
    def __init__(self, email, password):
        self.email = email
        self.password = password
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"
        
    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email: str):
        return "@" in email and "." in email
        
    @classmethod
    def update_max_profiles(cls, new_limit: int):
        if new_limit <= 0:
            print("Giới hạn profile phải lớn hơn 0.")
            return
        cls.max_profiles = new_limit
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")

    def add_profile(self, profile_name: str):
        if not profile_name.strip():
            print("Tên Profile không được để trống.")
            return
            
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return
            
        self.profiles.append(profile_name.strip())
        print(f"Đã thêm Profile: '{profile_name}' thành công!")

    def upgrade_plan(self, new_plan: str):
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Nâng cấp gói cước thành công. Gói hiện tại: {self.plan}")
        else:
            print("Gói cước không hợp lệ. Vui lòng chọn: Basic, Standard, hoặc Premium.")

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Nền tảng: {self.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")
        print(f"Danh sách Profile ({len(self.profiles)}/{NetflixAccount.max_profiles}):")
        if not self.profiles:
            print("  [Chưa có profile nào]")
        else:
            for idx, name in enumerate(self.profiles, 1):
                print(f"  {idx}. {name}")


def main():
    current_account = None
    
    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        match choice:
            case "1":
                print("--- ĐĂNG KÝ TÀI KHOẢN ---")
                email = input("Nhập Email: ")
                
                if not NetflixAccount.validate_email(email):
                    print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                    continue
                
                while True:
                    password = input("Nhập mật khẩu (từ 6 ký tự trở lên): ")
                    try:
                        current_account = NetflixAccount(email, password)
                        print("Đăng ký tài khoản thành công!")
                        break
                    except ValueError as e:
                        print(f"Lỗi: {e}") 
                        
            case "2":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    current_account.display_info()
                    
            case "3":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                    continue
                    
                print("--- THÊM NGƯỜI XEM ---")
                profile_name = input("Nhập tên Profile mới: ")
                current_account.add_profile(profile_name)
                
            case "4":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                    continue
                    
                print("--- NÂNG CẤP GÓI CƯỚC ---")
                print("Các gói hiện có: Basic, Standard, Premium")
                new_plan = input("Nhập tên gói cước muốn nâng cấp: ").strip()
                current_account.upgrade_plan(new_plan)
                
            case "5":
                print("--- CẬP NHẬT CHÍNH SÁCH NETFLIX (Admin) ---")
                print(f"Giới hạn Profile hiện tại: {NetflixAccount.max_profiles}")
                try:
                    new_limit = int(input("Nhập số lượng Profile tối đa mới: "))
                    NetflixAccount.update_max_profiles(new_limit)
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ.")
                    
            case "6":
                print("Tạm biệt! Hẹn gặp lại trên Netflix.")
                break
                
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6.")

if __name__ == "__main__":
    main()