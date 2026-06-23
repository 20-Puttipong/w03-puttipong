# string method
call_sign = " Bravo"
massage = "EMERGENCY RADIO"

# การจัดการ White Space
clean_call_sign = call_sign.strip()
print (clean_call_sign)

# การเปลี่ยนตัวพิมพ์
upper_call_sign = clean_call_sign.upper()
lower_massage = massage.lower()
print (upper_call_sign)
print (lower_massage)
 
# ตรวจสอบข้อความ
if "EMERGENCY" in lower_massage:
    print("มีข้อความอยู่")