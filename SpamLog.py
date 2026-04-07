import asyncio
from playwright.async_api import async_playwright
import os
from datetime import datetime
import pytz

# Cấu hình múi giờ Việt Nam
VN_TZ = pytz.timezone('Asia/Ho_Chi_Minh')

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_time():
    return datetime.now(VN_TZ).strftime("%H:%M:%S")

async def run_spamlog(url):
    clear()
    print(f"""
    ┌────────────────────────────────────────────────────────┐
    │           🔥 SPAMLOG BY HOANGPHU V1 🔥                 │
    │   Status: [PRO ENGINE] | System: [VPS/CODESPACES]      │
    │   Mục tiêu: Gây xung đột Session (Kick Login)          │
    └────────────────────────────────────────────────────────┘
    """)
    
    async with async_playwright() as p:
        # Chạy trình duyệt Chromium ngầm (không hiện cửa sổ)
        print(f"[{get_time()}] 🛡️ Đang khởi tạo Browser Stealth...")
        browser = await p.chromium.launch(headless=True)
        
        # Giả lập thiết bị Android thật để Garena không phát hiện bot
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Linux; Android 14; SM-A057F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.6261.119 Mobile Safari/537.36",
            viewport={'width': 360, 'height': 800}
        )
        
        page = await context.new_page()
        
        print(f"[{get_time()}] 📡 Đang kết nối mục tiêu...")

        count = 0
        while True:
            count += 1
            try:
                # Load URL chứa eat token để ép Garena nhận Session mới
                # Chế độ 'networkidle' giúp đảm bảo Garena đã xử lý xong login
                await page.goto(url, wait_until="networkidle", timeout=60000)
                
                print(f"[{get_time()}] 🔥 Lượt {count} | TRẠNG THÁI: OK! -> Đã gửi tín hiệu Kick.")
                
                # Sau mỗi lượt, nghỉ 3s rồi load lại để "đè" không cho máy kia vào lại
                await asyncio.sleep(3)
                
            except Exception as e:
                print(f"\n[{get_time()}] ⚠️ Kết nối gián đoạn, đang thử lại lượt {count}...")
                await asyncio.sleep(2)

if __name__ == "__main__":
    target_url = input("🔗 Dán URL KiosGamer (eat): ")
    if "eat=" in target_url:
        try:
            asyncio.run(run_spamlog(target_url))
        except KeyboardInterrupt:
            print(f"\n\n[{get_time()}] 🛑 Đã dừng Tool theo yêu cầu.")
    else:
        print("❌ URL không hợp lệ! Vui lòng kiểm tra lại token eat.")
