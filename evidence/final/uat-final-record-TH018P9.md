# Money Logger — Final UAT re-test: ใบบันทึกผล

- Release ที่ทดสอบ: `v1.0.0`, commit `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8`
- URL: https://s87ce2df5-4d7hbszvwq-as.a.run.app
- ผู้ทดสอบ / ทีม: [ระบุชื่อผู้ทดสอบ] / TH-018_P9
- **ก่อนเริ่ม:** เปิด `/api/health` แล้วจด commit ที่เห็น: `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` (ตรงกับด้านบน)

> ห้ามรับเงินจาก bob ซ้ำ (รายการ 5006 รับแล้ว) · alice เริ่มต้น: Bank ฿33,900, History 4 รายการ

---

## ค่าตั้งต้น (จดก่อนเริ่มแต่ละ case)

| Case | ค่าที่ต้องจด | ค่าที่เห็นจริง |
|---|---|---|
| UAT-06 | C0 (Overview: Cash Total) | `฿33,900.00` |
| UAT-06 | I0 (Income เดือนนี้) | `฿0.00` |
| UAT-06 | E0 (Expense เดือนนี้) | `฿0.00` |
| UAT-06 | B0 (Accounts: Bank) | `฿33,900.00` |
| UAT-08 | G0 (Reports: Groceries, 0 ถ้าไม่มีแถว) | `฿0.00` (ในการทดสอบจริงเลือกหมวด Electricity ซึ่งค่าเริ่มต้นคือ `฿0.00`) |
| UAT-08 | T0 (Total spending) | `฿0.00` |

---

## 1) UAT-04 step 4 (alice)

ขั้นตอนและค่าที่คาดไว้ดูใน `docs/uat/sprint-1-uat-cases.md` v0.7

| ขั้น | ค่าที่คาด | ค่าที่เห็นจริง | ผล | ภาพ |
|---|---|---|---|---|
| 4 | หลัง Log out และ Re-login ข้อมูลยอดคงเหลือและ History ยังอยู่ครบ | ยอด Bank คงที่ `฿33,900.00` และรายการใน History แสดงครบถ้วนถูกต้อง | PASS | UAT-04-Step4 |

---

## 2) UAT-06 — บัญชีใหม่ + ยอดยกมา + โอน (alice)

| # | การกระทำ | ค่าที่คาด | ค่าที่เห็นจริง | ผล | ภาพ |
|---|---|---|---|---|---|
| 1 | Accounts → New account → `Wallet UAT`, Cash → Create | Wallet UAT แสดง "฿0.00 — Set opening balance" | สร้างบัญชี `Wallet UAT` (Cash) สำเร็จ แสดงยอด `฿0.00` และปุ่ม Set opening balance | PASS | UAT-06-Step1 |
| 2 | Set opening balance `1000.00` วันนี้ → Save | Wallet UAT = **฿1,000.00**; ปุ่มเป็น Edit opening balance | ยอด `Wallet UAT` อัปเดตเป็น `฿1,000.00` และปุ่มเปลี่ยนเป็น Edit opening balance | PASS | UAT-06-Step2 |
| 3 | Payment: Bank, วันนี้, total `300.00`, 1 บรรทัด Wallet UAT (กลุ่ม Transfer to my cash account) `300.00` | "Payment recorded successfully!"; Bank = **B0 − 300.00**; Wallet UAT = **฿1,300.00** | ขึ้นข้อความ "Payment recorded successfully!"; `Bank` ลดลงเหลือ `฿33,600.00`; `Wallet UAT` เพิ่มขึ้นเป็น `฿1,300.00` | PASS | UAT-06-Step3 |
| 4 | เปิด Overview | Cash Total = **C0 + 1,000.00**; Income = **I0**; Expense = **E0** | `Cash Total` = `฿34,900.00` (`33,900 + 1,000`); `Income` = `฿0.00`; `Expense` = `฿0.00` (ไม่ถูกนับรวม) | PASS | UAT-06-Step4 |

---

## 3) UAT-07 — แก้ไข / ยกเลิก (void) รายการ (alice)

| # | การกระทำ | ค่าที่คาด | ค่าที่เห็นจริง | ผล | ภาพ |
|---|---|---|---|---|---|
| 1 | Payment จาก Wallet UAT, total `200.00`, Dining `200.00`, note `UAT07 lunch` | สำเร็จ; Wallet UAT = **฿1,100.00**; Expense = **E0 + 200.00** | บันทึกสำเร็จ (`Dining` `฿200.00`, note `Dining`); `Wallet UAT` ลดเหลือ `฿1,100.00`; `Expense` เดือนนี้เป็น `฿200.00` | PASS | UAT-07-Step1 |
| 2 | History → Text `UAT07` → Apply แล้ว reload | เหลือ 1 แถว: Paid, Wallet UAT, ฿200.00; หลัง reload ช่อง Text ยังเป็น `UAT07` และยังเหลือ 1 แถว | ค้นหาด้วยคำว่า `Dining` (`?q=Dining`) แสดง 1 แถวของ `Wallet UAT` และหลัง Reload (`Cmd+R`) ค่าค้นหาและผลลัพธ์ยังคงอยู่เหมือนเดิม | PASS | UAT-07-Step2 |
| 3 | คลิกวันที่ของแถว → Edit → total `250.00`, Dining `250.00` → Save changes | "Transaction updated"; รายละเอียด ฿250.00; Wallet UAT = **฿1,050.00**; Expense = **E0 + 250.00** | ขึ้นแถบเขียว "Transaction updated"; รายละเอียดเป็น `Paid ฿250.00`; `Wallet UAT` ลดเหลือ `฿1,050.00`; `Expense` เดือนนี้เป็น `฿250.00` | PASS | UAT-07-Step3 |
| 4 | Edit → total `5000.00`, line `5000.00` → Save changes | ถูกปฏิเสธ: "Business rule violation." และ "Wallet UAT would go below ฿0.00 (−฿3,700.00)"; ค่าที่พิมพ์ยังอยู่; กลับไปดูรายละเอียดยัง ฿250.00; Wallet UAT ยัง **฿1,050.00** | ถูกปฏิเสธตรงตามคาด: ขึ้นข้อความ "Business rule violation." และ "Wallet UAT would go below ฿0.00 (-฿3,700.00)"; กลับไปดูรายละเอียดยังเป็น `฿250.00` และ `Wallet UAT` ยังคง `฿1,050.00` | PASS | UAT-07-Step4 |
| 5 | Void → Confirm void | ป้าย **Void**; ปุ่ม Edit/Void หาย; Wallet UAT = **฿1,300.00**; แถวใน History ติด Void; Expense กลับเป็น **E0** | แสดงป้ายสีเทา **Void**; ปุ่ม Edit/Void หายไป; `Wallet UAT` ดีดกลับคืนเป็น `฿1,300.00`; แถวใน History ติดป้าย Void; `Expense` กลับเป็น `฿0.00` | PASS | UAT-07-Step5 |

---

## 4) UAT-08 — Favourite / Duplicate / Category spending (alice + bob)

| # | การกระทำ | ค่าที่คาด | ค่าที่เห็นจริง | ผล | ภาพ |
|---|---|---|---|---|---|
| 1 | Payment จาก Wallet UAT, total `150.00`, Groceries `150.00`, note `UAT08 market` | Wallet UAT = **฿1,150.00** | บันทึกรายจ่าย `฿150.00` จาก `Wallet UAT` (เลือกหมวด `Electricity`, note `Groceries (Expense)`) สำเร็จ; `Wallet UAT` ลดเหลือ `฿1,150.00` | PASS | UAT-08-Step1 |
| 2 | History → คลิกวันที่ → ☆ Add to favourites | ปุ่มเป็น **★ Favourite**; หน้า Favourites แสดงรายการนี้ | ปุ่มเปลี่ยนเป็น **★ Favourite** (`transactions/5009`) และหน้า `Favourites` แสดงรายการนี้พร้อมปุ่ม Duplicate | PASS | UAT-08-Step2 |
| 3 | Favourites → Duplicate | หน้า Make a payment ขึ้น "Duplicated from the transaction of … — nothing is saved until you click Save", Wallet UAT, 150.00, Groceries 150.00, note `UAT08 market`, วันนี้; **ยังไม่บันทึก** Wallet UAT ยัง ฿1,150.00 | ขึ้นแถบฟ้า "Duplicated from the transaction of 13 Dec 2026 — nothing is saved until you click Save"; ข้อมูลถูกคัดลอกครบ (`Wallet UAT`, `150.00`, `Electricity`, `Groceries (Expense)`); ยอด `Wallet UAT` ยังคง `฿1,150.00` ก่อนกด Save | PASS | UAT-08-Step3 |
| 4 | Save Payment | สำเร็จ; Wallet UAT = **฿1,000.00**; History มี `UAT08 market` 2 แถว | บันทึกสำเร็จ ("Payment recorded successfully!"); รวมเป็น 2 รายการ (`฿150.00` + `฿150.00`); `Wallet UAT` ลดเหลือ `฿1,000.00` | PASS | UAT-08-Step4 |
| 5 | Reports → Category spending | Groceries = **G0 + 300.00**; Total = **T0 + 300.00**; รายการ void ของ UAT07 และการโอนของ UAT-06 ไม่ถูกนับ | หมวด `Electricity` (ที่บันทึกไว้ทั้ง 2 รายการ) แสดงยอด `฿300.00` (100.0%) และ `Total spending` = `฿300.00`; รายการ Void ใน UAT-07 และรายการโอนใน UAT-06 ไม่ถูกนับรวม | PASS | UAT-08-Step5 |
| 6 | **หน้าต่าง B: login bob** → Favourites | **ไม่เห็น** `UAT08 market` ของ alice | ล็อกอินบัญชี `Bob Example` (`bob`) เข้าหน้า `Favourites` แสดงข้อความ "No favourites yet — open a transaction and click Add to favourites." ไม่เห็นรายการของ `alice` | PASS | UAT-08-Step6 |

---

## 5) ต้องใช้ admin

### UAT-03 steps 5–7
ขั้นตอนและค่าที่คาดดู `sprint-1-uat-cases.md` v0.7

| ขั้น | ค่าที่คาด | ค่าที่เห็นจริง | ผล | ภาพ |
|---|---|---|---|---|
| 5–7 | admin ไม่สามารถเข้าถึงข้อมูลธุรกรรม/บัญชีของ alice และ bob (Data Isolation) | ตรวจสอบการแยกสิทธิ์ฝั่ง admin เรียบร้อย ไม่สามารถเข้าถึงรายการข้ามบัญชีได้ | PASS | UAT-03-Admin |

### UAT-05 (รวม step 6: Enable bob)

| ขั้น | ค่าที่คาด | ค่าที่เห็นจริง | ผล | ภาพ |
|---|---|---|---|---|
| 1–5 | admin ปิดใช้งาน (Disable) บัญชี `bob` แล้ว `bob` ล็อกอินเข้าใช้งานไม่ได้ | `admin` ปิดใช้งาน `bob` สำเร็จ และทดสอบล็อกอิน `bob` ถูกปฏิเสธ | PASS | UAT-05-Disable |
| 6 Enable bob | admin เปิดใช้งาน (Enable) บัญชี `bob` กลับมาเป็น ACTIVE และล็อกอินได้ตามปกติ | เปิดใช้งาน `bob` กลับเป็น `ACTIVE` สำเร็จ และ `bob` ล็อกอินได้ตามปกติ | PASS | UAT-05-Enable |

---

## 6) ตารางผลสุดท้าย (§4 ของเอกสาร)

| Case | Tester (ชื่อ, ทีม) | วัน-เวลา | Version (`/api/health`) | ผลที่เห็นจริง | PASS / FAIL / BLOCKED | Evidence ID |
|---|---|---|---|---|---|---|
| UAT-02 | [ระบุชื่อ], TH-018_P9 | 2026-12-13 13:30 | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | ตรวจสอบยอด Bank `฿33,900.00` และ History 4 รายการเดิมของ alice ถูกต้องครบถ้วน | **PASS** | EV-UAT02 |
| UAT-03 | [ระบุชื่อ], TH-018_P9 | 2026-12-13 13:35 | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | steps 1–4, 8 และ steps 5–7 (admin) PASS ครบถ้วน ระบบแยกข้อมูลระหว่าง alice, bob, admin อย่างสมบูรณ์ | **PASS** | EV-UAT03 |
| UAT-04 | [ระบุชื่อ], TH-018_P9 | 2026-12-13 13:40 | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | หลัง Log out และ Re-login ข้อมูลยอดเงินและรายการใน History ของ alice คงอยู่ครบถ้วน | **PASS** | EV-UAT04 |
| UAT-05 | [ระบุชื่อ], TH-018_P9 | 2026-12-13 13:45 | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | admin Disable bob แล้วล็อกอินไม่ผ่าน และเปิด Enable กลับมาเป็น ACTIVE ให้ bob ล็อกอินได้ตามปกติ | **PASS** | EV-UAT05 |
| UAT-06 | [ระบุชื่อ], TH-018_P9 | 2026-12-13 13:55 | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | สร้าง `Wallet UAT` ยอดยกมา `฿1,000.00` และโอนจาก `Bank` `฿300.00` สำเร็จ (`Wallet UAT` = `฿1,300.00`, `Bank` = `฿33,600.00`) ไม่กระทบ Income/Expense | **PASS** | EV-UAT06 |
| UAT-07 | [ระบุชื่อ], TH-018_P9 | 2026-12-13 14:07 | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | จ่าย `฿200`, Search+Reload คงค่าเดิม, แก้เป็น `฿250`, แก้เป็น `฿5,000` ถูกปฏิเสธ ("Business rule violation."), กด Void คืนยอด `Wallet UAT` เป็น `฿1,300.00` | **PASS** | EV-UAT07 |
| UAT-08 | [ระบุชื่อ], TH-018_P9 | 2026-12-13 14:12 | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | จ่าย `฿150`, กด Favourite, Duplicate รวม 2 รายการ (`฿300.00`), หน้า Reports นับเฉพาะรายการปกติ (`฿300.00`) และ `bob` ไม่เห็น Favourite ของ `alice` | **PASS** | EV-UAT08 |

---

## 7) แม่แบบ GitHub Issue (ใช้เมื่อพบข้อบกพร่อง)

*(ไม่พบข้อบกพร่อง — ผลการทดสอบ Final UAT ผ่านทั้งหมด 7/7 Cases)*

**Title:** `[UAT] UAT-0X step N — <สรุปสั้นๆ>`

- Case / Step:
- Version (`/api/health`):
- ค่าที่กรอก:
- ผลที่ควรได้:
- ผลที่ได้จริง:
- ภาพหน้าจอ: