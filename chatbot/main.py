import google.generativeai as genai
import os
import sys
from dotenv import load_dotenv
load_dotenv()
# 1. การจัดการ API Key อย่างปลอดภัย
# ดึง API Key จาก Environment Variable ที่ชื่อว่า 'GEMINI_API_KEY'
API_KEY = os.environ.get("GEMINI_API_KEY")

if not API_KEY:
    print("❌ ข้อผิดพลาด: ไม่พบ API Key.")
    print("กรุณาตั้งค่า Environment Variable ชื่อ 'GEMINI_API_KEY' ก่อนรันโค้ด.")
    sys.exit(1) # จบโปรแกรมถ้าไม่มีคีย์

genai.configure(api_key=API_KEY)


# 2. อ่าน SYSTEM_PROMPT จากไฟล์
try:
    with open("SYSTEM_PROMPT", "r", encoding="utf-8") as f:
        SYSTEM_PROMPT = f.read()
except FileNotFoundError:
    print("❌ ข้อผิดพลาด: ไม่พบไฟล์ 'SYSTEM_PROMPT'.")
    sys.exit(1)

# 3. ตั้งค่าโมเดล
# แนะนำให้ใช้ gemini-2.5-flash สำหรับ Chatbot ทั่วไป
model = genai.GenerativeModel(
    model_name='gemini-2.5-flash', 
    system_instruction=SYSTEM_PROMPT
)

# 4. เริ่มต้นการสนทนา (เพื่อให้ AI จำเรื่องที่คุยได้)
chat = model.start_chat(history=[])

print("--- เริ่มต้นคุยกับ AI  (พิมพ์ 'จบ' เพื่อจบ) ---")
print(f"AI: สวัสดี! พร้อมที่จะคุยกับคุณแล้ว {SYSTEM_PROMPT.split()[0]} ^_^")

# 5. วนรับค่าจากการพิมพ์
while True:
    try:
        user_input = input("คุณ: ")
    except EOFError: # ป้องกันกรณีถูกรันในสภาพแวดล้อมที่ไม่มี input
        break
        
    if user_input.lower() == 'จบ':
        break

    # 6. ส่งข้อความไปหา Gemini
    try:
        response = chat.send_message(user_input)

        # 7. พิมพ์คำตอบ
        print(f"AI: {response.text}")
        print("--- -------------------------------- ---")
    except Exception as e:
        print(f"⚠️ เกิดข้อผิดพลาดในการเรียกใช้ API: {e}")
        print("--- -------------------------------- ---")
        # สามารถเลือกที่จะ break หรือ continue ก็ได้

print("--- จบการสนทนา ---")