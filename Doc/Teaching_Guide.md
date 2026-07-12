# คู่มือการสอน — Python Programming Fundamentals

> เอกสารนี้สำหรับผู้สอนเพื่อใช้เป็นแนวทางในการสอนคอร์ส Python พื้นฐาน

---

## ภาพรวมคอร์ส

| บท | หัวข้อ | เวลาโดยประมาณ | ไฟล์ |
|---|---|---|---|
| 1 | Introduction — Python และ Jupyter Notebook | 1 ชั่วโมง | `01 Python Basics/01-1-introduction.ipynb` |
| 2 | ชนิดข้อมูลและตัวแปร | 1.5 ชั่วโมง | `02 Data Types and Variables/02-1-data-types-variables.ipynb` |
| 3 | List | 2 ชั่วโมง | `03 Data Structures/03-1-list.ipynb` |
| 4 | Tuple | 1 ชั่วโมง | `03 Data Structures/03-2-tuple.ipynb` |
| 5 | Dictionary และ Set | 1.5 ชั่วโมง | `03 Data Structures/03-3-dictionary-set.ipynb` |
| 6 | เงื่อนไข if-else | 1.5 ชั่วโมง | `04 Control Flow/04-1-if-else.ipynb` |
| 7 | while loop | 1 ชั่วโมง | `04 Control Flow/04-2-while.ipynb` |
| 8 | for loop | 1.5 ชั่วโมง | `04 Control Flow/04-3-for-loop.ipynb` |
| 9 | Functions | 2 ชั่วโมง | `05 Functions/05-1-functions.ipynb` |
| 10 | OOP เบื้องต้น | 2 ชั่วโมง | `05 Functions/05-2-oop-basics.ipynb` |
| 11 | List Comprehension | 1 ชั่วโมง | `06 Advanced Topics/06-1-list-comprehension.ipynb` |
| 12 | String ขั้นสูง | 1 ชั่วโมง | `06 Advanced Topics/06-2-string-advanced.ipynb` |
| 13 | File I/O และ Error Handling | 1.5 ชั่วโมง | `06 Advanced Topics/06-3-file-io-error-handling.ipynb` |
| 14 | NumPy และ SciPy | 2 ชั่วโมง | `07 Data Science/07-1-numpy-scipy.ipynb` |
| 15 | CSV และ Pandas | 2 ชั่วโมง | `07 Data Science/07-2-csv-pandas.ipynb` |

**รวมเวลาโดยประมาณ: ~23 ชั่วโมง** (ไม่รวมแบบฝึกหัด)

---

## แนวทางการสอนแต่ละบท

---

### บทที่ 1 — Introduction

**เป้าหมาย:** ให้นักเรียนรู้สึกสบายใจกับ Jupyter และพิมพ์โค้ดครั้งแรกได้

**ลำดับการสอน:**
1. สาธิตการเปิด Jupyter และประเภทของ Cell
2. ให้นักเรียนรัน `print("Hello World!")` ด้วยตัวเอง
3. สอน Shortcut ที่ใช้บ่อย (`Shift+Enter`, `A`, `B`, `DD`)
4. อธิบาย comment และ print() พร้อมตัวอย่าง
5. แนะนำ Library — ให้ run ตัวอย่าง math, random, numpy

**จุดที่นักเรียนมักติด:**
- ลืมกด Shift+Enter แล้วสงสัยว่าทำไม code ไม่ทำงาน
- พิมพ์ผิดใน print เช่น `Print()` (P ใหญ่)

**Tips สำหรับผู้สอน:**
- ให้นักเรียนสร้าง notebook ใหม่เองก่อน แล้วค่อยเปิดไฟล์ที่เตรียมไว้
- ใช้ Live_Code folder สาธิตแบบ type-along

---

### บทที่ 2 — ชนิดข้อมูลและตัวแปร

**เป้าหมาย:** เข้าใจการเก็บข้อมูลและชนิดพื้นฐาน 4 ตัว

**ลำดับการสอน:**
1. อุปมาตัวแปร = กล่องใส่ข้อมูล
2. สอน int, float, str, bool พร้อม type()
3. สาธิต arithmetic operators
4. อธิบาย Type Casting — ทำไมต้องแปลง
5. ฝึก input() — รับค่าจากผู้ใช้

**จุดที่นักเรียนมักติด:**
- ลืมว่า `input()` คืน string เสมอ → ต้องแปลงก่อนคำนวณ
- สับสน `=` (กำหนดค่า) กับ `==` (เปรียบเทียบ)
- รวม str กับ int โดยตรงโดยไม่แปลง → TypeError

**Tips สำหรับผู้สอน:**
- ให้นักเรียนเขียนโปรแกรมคำนวณ BMI — ครอบคลุม input(), float(), การคำนวณ, f-string

---

### บทที่ 3 — List

**เป้าหมาย:** จัดการข้อมูลหลายค่าได้

**ลำดับการสอน:**
1. สาธิตการสร้าง List และ index (positive/negative)
2. Slicing `[start:stop:step]` — สาธิตด้วย list ตัวเลข 0–9
3. Methods: append, insert, extend, remove, pop
4. sort() vs sorted()
5. Loop กับ List: for, enumerate, zip

**จุดที่นักเรียนมักติด:**
- Index เริ่มจาก 0 ไม่ใช่ 1
- sort() แก้ List เดิม / sorted() สร้าง List ใหม่
- IndexError เมื่อ index เกินขอบเขต

**Tips สำหรับผู้สอน:**
- วาด diagram index บนกระดาน
- ให้นักเรียนทำ exercise จัดการ shopping list

---

### บทที่ 4–5 — Tuple, Dictionary และ Set

**เป้าหมาย:** เข้าใจว่าต้องใช้ structure ไหนในสถานการณ์ใด

**ตารางเปรียบเทียบให้นักเรียน:**

| Structure | Ordered | Mutable | Duplicates | ใช้เมื่อ |
|---|---|---|---|---|
| List | ✅ | ✅ | ✅ | ข้อมูลที่เปลี่ยนได้ เรียงลำดับ |
| Tuple | ✅ | ❌ | ✅ | ข้อมูลคงที่ เช่น พิกัด, RGB |
| Set | ❌ | ✅ | ❌ | ต้องการค่าไม่ซ้ำ |
| Dict | ✅ (Python 3.7+) | ✅ | Key: ❌ | ข้อมูลที่มีป้ายกำกับ |

**Tips สำหรับผู้สอน:**
- ใช้ตัวอย่างจริง เช่น Dict เก็บข้อมูลนักเรียน `{"name": "สมชาย", "score": 85}`

---

### บทที่ 6–8 — Control Flow

**เป้าหมาย:** เขียนเงื่อนไขและวนซ้ำได้ถูกต้อง

**ลำดับการสอน (if-else):**
1. if → if-else → if-elif-else
2. Comparison operators: `==`, `!=`, `>`, `<`, `>=`, `<=`
3. Logical operators: `and`, `or`, `not`
4. Nested if และ Ternary expression

**ลำดับการสอน (while และ for):**
1. while — ใช้เมื่อไม่รู้จำนวนรอบล่วงหน้า
2. for — ใช้เมื่อรู้จำนวนรอบหรือวน Sequence
3. break, continue, else
4. range() — `range(start, stop, step)`

**จุดที่นักเรียนมักติด:**
- while ลืม update condition → infinite loop
- สับสน break vs continue
- indent ผิด → IndentationError

**Tips สำหรับผู้สอน:**
- ฝึก while ด้วยเกม "ทายตัวเลข"
- ฝึก for ด้วยการคำนวณ factorial และสร้าง pattern ดาว

---

### บทที่ 9 — Functions

**เป้าหมาย:** เข้าใจหลักการ reusability และเขียน function ได้

**ลำดับการสอน:**
1. ทำไมต้องมี function? — ตัวอย่าง code ซ้ำๆ
2. def, parameters, return
3. Default arguments, keyword arguments
4. Scope (local vs global)
5. Lambda, filter(), map()

**จุดที่นักเรียนมักติด:**
- สับสน parameter กับ argument
- ลืม return → function คืน None
- Variable scope — ใช้ตัวแปรใน function แต่ไม่ได้ pass เข้ามา

**Tips สำหรับผู้สอน:**
- ให้ refactor code เดิมที่ทำซ้ำให้เป็น function
- ฝึก lambda กับ sorted() เพื่อเรียง list ของ dict

---

### บทที่ 10 — OOP เบื้องต้น

**เป้าหมาย:** เข้าใจ Class/Object และนำไปใช้จัดระเบียบ code ได้

**ลำดับการสอน:**
1. อธิบาย analogy: Class = แบบพิมพ์เขียว, Object = สิ่งที่สร้างจากแบบ
2. สร้าง Class แรก — BankAccount
3. `__init__` และ self
4. Instance methods
5. Encapsulation — private attribute + property
6. Inheritance — Animal → Dog, Cat
7. Method Overriding + Polymorphism

**จุดที่นักเรียนมักติด:**
- ลืม `self` ใน method → TypeError
- ลืมเรียก `super().__init__()` ใน Subclass
- สับสนว่า `self` คืออะไร — ต้องอธิบายซ้ำหลายครั้ง

**Tips สำหรับผู้สอน:**
- เริ่มจาก class ง่ายๆ ก่อน เช่น `Dog` หรือ `Student`
- ให้นักเรียน design class เองก่อน code — วาด UML อย่างง่าย
- ใช้ `print(type(obj))` และ `isinstance()` เพื่อให้เห็นภาพ

---

### บทที่ 11–13 — Advanced Topics

**List Comprehension:**
- เปรียบเทียบกับ for loop เดิมก่อน
- `[expr for x in iterable if condition]`
- ระวัง: อย่าซับซ้อนเกินไป — อ่านยาก

**String Advanced:**
- เน้น split/join เพราะใช้มากกับ CSV และ log
- f-string formatting: `:.2f`, `:,`, `:<15`, `:>15`

**File I/O:**
- เน้นการใช้ `with open(...)` เสมอ
- สอน try-except ควบคู่กัน — อ่านไฟล์ที่ไม่มีอยู่จริง

---

### บทที่ 14–15 — Data Science

**NumPy:**
- เปรียบเทียบ List vs Array (speed, vectorized operation)
- Array creation: `np.array()`, `np.zeros()`, `np.arange()`
- Operations: mean, std, max, min, reshape

**Pandas:**
- DataFrame = ตาราง Excel ใน Python
- อ่านไฟล์: `pd.read_csv()`
- สำรวจข้อมูล: `head()`, `info()`, `describe()`
- กรอง: `df[df["col"] > value]`
- GroupBy: `df.groupby("col").mean()`

---

## แนวทางทั่วไปสำหรับผู้สอน

### โครงสร้างคลาสที่แนะนำ (60–90 นาที)

```
10 นาที  — ทบทวนบทก่อนหน้า (ถามนักเรียน)
15 นาที  — อธิบายแนวคิด + ดู notebook header และ objectives
25 นาที  — Type-along: สาธิตพร้อม Live_Code notebook
15 นาที  — นักเรียนทำแบบฝึกหัด
10 นาที  — เฉลยและถาม-ตอบ
 5 นาที  — Preview บทถัดไป
```

### การใช้ไฟล์

| ไฟล์ | ใช้เมื่อ |
|---|---|
| `XX/Live_Code/` | ระหว่างสาธิตสด — พิมพ์ code ให้นักเรียนดู |
| `XX/XX-X-name.ipynb` | notebook หลักที่นักเรียนเปิดเรียน |
| `XX/Doc/` | PDF เอกสารประกอบ — แจกหลังสอน |
| `00 Course Overview/python-cheat-sheet.ipynb` | แจกทุกคลาสเป็น reference |
| `00 Course Overview/เฉลยแบบฝึกหัด_ทุกบท.ipynb` | เปิดให้ดูหลังนักเรียนลองทำเอง |

### ข้อแนะนำ

- **อย่าเร่ง** — OOP และ Control Flow ต้องใช้เวลา ให้นักเรียน type-along จริงๆ
- **ใช้ตัวอย่างจริง** — เปลี่ยนชื่อตัวแปรให้เป็นบริบทที่นักเรียนคุ้นเคย
- **Error is OK** — เมื่อเกิด error ให้อ่าน traceback ด้วยกัน ไม่ใช่รีบแก้
- **แบบฝึกหัด** — ให้ทำในคลาส ไม่ใช่การบ้าน เพื่อให้ถามได้ทันที

---

## Prerequisites สำหรับนักเรียน

- มีคอมพิวเตอร์ที่ติดตั้ง Python 3.10+ และ Jupyter Notebook หรือ VS Code
- Package ที่ต้องมี: `numpy`, `pandas`, `matplotlib`
  ```bash
  pip install numpy pandas matplotlib
  ```

---

*เอกสารนี้ปรับปรุงล่าสุดตามโครงสร้างคอร์สที่จัดระเบียบแล้ว*
