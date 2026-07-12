# Requirements Document

## Introduction

โปรเจกต์นี้เป็นการปรับโครงสร้างและปรับปรุงเนื้อหาของคอร์ส Python Learning สำหรับการเรียนการสอนในชั้นเรียน โดยมีเป้าหมายหลัก 2 ด้าน คือ (1) จัดโครงสร้างโฟลเดอร์ใหม่ให้แต่ละหัวข้อมีโฟลเดอร์เป็นของตัวเอง และ (2) ปรับเนื้อหาใน Jupyter Notebook ให้เป็นมาตรฐาน เป็นทางการ และพร้อมใช้งานในห้องเรียน

คอร์สครอบคลุมเนื้อหาตั้งแต่ Python เบื้องต้นจนถึงการวิเคราะห์ข้อมูลด้วย NumPy และ Pandas โดยใช้ภาษาไทยเป็นหลักในการอธิบาย และภาษาอังกฤษสำหรับ code และ technical term

## Glossary

- **Restructurer**: ระบบหรือกระบวนการที่จัดโครงสร้างโฟลเดอร์และเคลื่อนย้ายไฟล์
- **Content_Formatter**: กระบวนการปรับปรุงเนื้อหา markdown และ code ใน notebook
- **Notebook**: ไฟล์ Jupyter Notebook นามสกุล `.ipynb`
- **Topic_Folder**: โฟลเดอร์ที่รวมเนื้อหาของหัวข้อเดียว เช่น `01 Python Basics/`
- **Doc_Subfolder**: โฟลเดอร์ `Doc/` ภายใน Topic_Folder สำหรับเก็บเอกสาร PDF ที่เกี่ยวข้อง
- **Live_Code_Folder**: โฟลเดอร์ `Live_Code/` ที่เก็บ notebook สำหรับสาธิตสดในชั้นเรียน
- **Markdown_Cell**: cell ประเภท markdown ใน Jupyter Notebook ที่ใช้อธิบายเนื้อหา
- **Code_Cell**: cell ประเภท code ใน Jupyter Notebook ที่มี Python code
- **kebab-case**: รูปแบบการตั้งชื่อไฟล์ด้วยตัวอักษรพิมพ์เล็กและคั่นด้วย `-` เช่น `01-1-introduction.ipynb`
- **Standard_Template**: โครงสร้าง markdown มาตรฐานที่กำหนดไว้สำหรับ Notebook ทุกไฟล์

---

## Requirements

### Requirement 1: จัดโครงสร้างโฟลเดอร์แบบ Topic-Based

**User Story:** As an instructor, I want each topic to have its own folder, so that students can navigate the course materials easily and each lesson is self-contained.

#### Acceptance Criteria

1. THE Restructurer SHALL สร้างโฟลเดอร์ตามหัวข้อในโครงสร้างต่อไปนี้:
   - `01 Python Basics/`
   - `02 Data Types and Variables/`
   - `03 Data Structures/`
   - `04 Control Flow/`
   - `05 Functions/`
   - `06 Advanced Topics/`
   - `07 Data Science/`

2. THE Restructurer SHALL สร้าง `Doc/` subfolder ภายในทุก Topic_Folder

3. THE Restructurer SHALL สร้าง `Live_Code/` subfolder ภายในทุก Topic_Folder

4. WHEN การจัดโฟลเดอร์เสร็จสมบูรณ์, THE Restructurer SHALL คงไว้ซึ่งไฟล์ทุกไฟล์โดยไม่มีการสูญหาย และ IF THE Restructurer ตรวจพบว่าไฟล์ใดอาจสูญหาย, THEN THE Restructurer SHALL หยุดการดำเนินการทันทีและคงโครงสร้างเดิมไว้

5. THE Restructurer SHALL ย้าย notebook ที่มีอยู่แล้วไปยัง Topic_Folder ที่ตรงกันตามตารางการแมปนี้:

   | ไฟล์เดิม | Topic_Folder เป้าหมาย |
   |---|---|
   | `00_Introduction.ipynb` | `01 Python Basics/` |
   | `01_DataType_and_Variable.ipynb` | `02 Data Types and Variables/` |
   | `02_List.ipynb` | `03 Data Structures/` |
   | `03_Tuple.ipynb` | `03 Data Structures/` |
   | `07_Dictionary_and_Set.ipynb` | `03 Data Structures/` |
   | `04_If_Else.ipynb` | `04 Control Flow/` |
   | `05_While.ipynb` | `04 Control Flow/` |
   | `06_For_Loop.ipynb` | `04 Control Flow/` |
   | `08_Function copy.ipynb` | `05 Functions/` |
   | `10_List_Comprehension.ipynb` | `06 Advanced Topics/` |
   | `02_String_Advanced.ipynb` | `06 Advanced Topics/` |
   | `11_File_IO_and_Error_Handling.ipynb` | `06 Advanced Topics/` |
   | `12_NumPy_and_Scipy.ipynb` | `07 Data Science/` |
   | `13_CSV_and_Pandas.ipynb` | `07 Data Science/` |

6. IF การย้าย notebook ล้มเหลวหลังจากสร้างโครงสร้างโฟลเดอร์แล้ว, THEN THE Restructurer SHALL คงโครงสร้างโฟลเดอร์ที่สร้างไว้โดยไม่ rollback และ THE Restructurer SHALL รายงานข้อผิดพลาดสำหรับไฟล์ที่ย้ายไม่สำเร็จ

---

### Requirement 2: เปลี่ยนชื่อไฟล์เป็น kebab-case

**User Story:** As an instructor, I want notebook filenames to follow a consistent kebab-case naming convention, so that filenames are readable, sortable, and compatible across operating systems.

#### Acceptance Criteria

1. THE Restructurer SHALL เปลี่ยนชื่อ Notebook ทุกไฟล์ให้อยู่ในรูปแบบ kebab-case ตามตารางต่อไปนี้:

   | ชื่อเดิม | ชื่อใหม่ |
   |---|---|
   | `00_Introduction.ipynb` | `01-1-introduction.ipynb` |
   | `01_DataType_and_Variable.ipynb` | `02-1-data-types-variables.ipynb` |
   | `02_List.ipynb` | `03-1-list.ipynb` |
   | `03_Tuple.ipynb` | `03-2-tuple.ipynb` |
   | `07_Dictionary_and_Set.ipynb` | `03-3-dictionary-set.ipynb` |
   | `04_If_Else.ipynb` | `04-1-if-else.ipynb` |
   | `05_While.ipynb` | `04-2-while.ipynb` |
   | `06_For_Loop.ipynb` | `04-3-for-loop.ipynb` |
   | `08_Function copy.ipynb` | `05-1-functions.ipynb` |
   | `10_List_Comprehension.ipynb` | `06-1-list-comprehension.ipynb` |
   | `02_String_Advanced.ipynb` | `06-2-string-advanced.ipynb` |
   | `11_File_IO_and_Error_Handling.ipynb` | `06-3-file-io-error-handling.ipynb` |
   | `12_NumPy_and_Scipy.ipynb` | `07-1-numpy-scipy.ipynb` |
   | `13_CSV_and_Pandas.ipynb` | `07-2-csv-pandas.ipynb` |

2. IF ไฟล์ชื่อใหม่มีอยู่แล้วใน destination, THEN THE Restructurer SHALL หยุดการดำเนินการ restructuring ทั้งหมดทันที และแจ้งเตือนผู้ใช้เกี่ยวกับ conflict นั้น โดยไม่ overwrite ไฟล์ใด

3. THE Restructurer SHALL ตั้งชื่อไฟล์ใหม่ทั้งหมดด้วยตัวอักษรพิมพ์เล็กและใช้ `-` คั่นระหว่างคำ

---

### Requirement 3: กระจาย PDF ไปยัง Topic_Folder ที่เหมาะสม

**User Story:** As a student, I want the reference PDF documents to be placed alongside the relevant notebook, so that I can access course materials and documentation in one place without searching through a separate folder.

#### Acceptance Criteria

1. THE Restructurer SHALL ย้าย PDF ไปยัง Doc_Subfolder ของ Topic_Folder ที่ตรงกันตามตารางต่อไปนี้:

   | ไฟล์ PDF เดิม | Doc_Subfolder เป้าหมาย |
   |---|---|
   | `Doc/Introduction to Python.pdf` | `01 Python Basics/Doc/` |
   | `Doc/Python_Data_Essentials.pdf` | `02 Data Types and Variables/Doc/` |
   | `Doc/Mastering_Python_Lists.pdf` | `03 Data Structures/Doc/` |
   | `Doc/Python_Tuple_Essentials.pdf` | `03 Data Structures/Doc/` |
   | `Doc/Python_Control_Flow.pdf` | `04 Control Flow/Doc/` |
   | `Doc/Python_Data_Science_Foundations.pdf` | `07 Data Science/Doc/` |

2. IF ไฟล์ PDF ไม่มี Topic_Folder ที่ตรงกัน, THEN THE Restructurer SHALL คง PDF นั้นไว้ใน `Doc/` ที่ root โดยไม่ลบทิ้ง

3. WHEN การย้าย PDF เสร็จสมบูรณ์, THE Restructurer SHALL คงเนื้อหาของไฟล์ PDF ไว้ครบถ้วน (ไม่มีการเปลี่ยนแปลงเนื้อหา)

---

### Requirement 4: กำหนด Standard Template สำหรับ Markdown Cell แรกของ Notebook

**User Story:** As an instructor, I want every notebook to start with a consistent header structure, so that the course materials look professional and students can quickly understand the scope and navigation of each lesson.

#### Acceptance Criteria

1. THE Content_Formatter SHALL ใช้ Standard_Template ต่อไปนี้สำหรับ Markdown_Cell แรกของ Notebook ทุกไฟล์:

   ```markdown
   # บทที่ [N] — [ชื่อบท]

   **วัตถุประสงค์การเรียนรู้ (Learning Objectives)**
   - [objective 1]
   - [objective 2]

   ---

   ## สารบัญ
   1. [หัวข้อย่อย 1]
   2. [หัวข้อย่อย 2]
   ```

2. THE Content_Formatter SHALL ใช้ชื่อบทในรูปแบบ `# บทที่ N — ชื่อบท` โดยไม่มี emoji

3. THE Content_Formatter SHALL ใช้ `## สารบัญ` หรือ `## Table of Contents` แทนการใช้ emoji นำหน้า เช่น `## 📋 สารบัญ`

4. THE Content_Formatter SHALL ใช้หัวข้อ section ในรูปแบบ `## N. ชื่อหัวข้อ` โดยไม่มี emoji นำหน้าชื่อหัวข้อ

---

### Requirement 5: ลบ Emoji ออกจาก Heading และ Markdown Cell

**User Story:** As an instructor, I want the notebook content to be free of decorative emoji in headings and section titles, so that the materials look formal and appropriate for classroom use.

#### Acceptance Criteria

1. THE Content_Formatter SHALL ลบ emoji ทั้งหมดออกจาก heading level 1–3 (ที่ขึ้นต้นด้วย `#`, `##`, `###`)

2. THE Content_Formatter SHALL ลบ emoji ออกจากประโยคในเนื้อหาที่ใช้เพื่อการตกแต่งเท่านั้น เช่น `เหมือนตะกร้าที่ใส่ของได้หลายอย่าง 🧺`

3. WHERE เนื้อหาต้องการ emoji เพื่อความหมายทางเทคนิคหรือเป็น output ของ code, THE Content_Formatter SHALL คง emoji นั้นไว้โดยไม่ลบ โดยใช้ context markers เป็นเกณฑ์ตัดสิน ได้แก่ emoji ที่อยู่ใน code block, อยู่ถัดจาก technical term, หรือมี annotation ระบุไว้ชัดเจน

4. WHEN emoji ถูกลบออกจากข้อความ, THE Content_Formatter SHALL คงความหมายและเนื้อหาของประโยคไว้ครบถ้วน โดยปรับเฉพาะการลบ emoji เท่านั้น

---

### Requirement 6: เติมเนื้อหาใน Code Cell ที่ยังไม่สมบูรณ์

**User Story:** As a student, I want every code cell in the main notebooks to contain complete and runnable code, so that I can run all cells without encountering incomplete examples.

#### Acceptance Criteria

1. THE Content_Formatter SHALL ระบุ Code_Cell ที่มีเนื้อหาไม่ครบ ได้แก่:
   - cell ที่มีเฉพาะ comment แต่ไม่มี code (เช่น `# for loop ธรรมดา` โดยไม่มี code ตามมา)
   - cell ที่มี code บางส่วน commented out อย่างไม่ตั้งใจ
   - cell ที่มี `pass` หรือเว้นว่างไว้เป็น placeholder

2. WHEN Code_Cell มีเนื้อหาไม่ครบ, THE Content_Formatter SHALL เติม code ที่สมบูรณ์และ runnable ให้สอดคล้องกับบริบทของบท

3. WHEN เติม code เสร็จแล้ว, THE Content_Formatter SHALL ทดสอบให้มั่นใจว่า code ใน cell นั้น runnable ได้โดยไม่เกิด error

4. THE Content_Formatter SHALL คงรูปแบบและสไตล์ของ code เดิม (ใช้ภาษาไทยใน comment อธิบาย, ภาษาอังกฤษในชื่อตัวแปรและ function)

---

### Requirement 7: ปรับภาษา Markdown ให้เป็นทางการ

**User Story:** As an instructor, I want the explanatory text in notebooks to use formal Thai language suitable for classroom instruction, so that the materials reflect a professional educational standard.

#### Acceptance Criteria

1. THE Content_Formatter SHALL แทนที่การเปรียบเทียบแบบไม่เป็นทางการด้วยคำอธิบายที่เป็นทางการ เช่น:
   - `เหมือนตะกร้าที่ใส่ของได้หลายอย่าง` → `ใช้สำหรับเก็บข้อมูลหลายค่าในตัวแปรเดียว`
   - `เหมือนการซื้อของสำเร็จรูปมาทำอาหาร` → `คือชุดของ code สำเร็จรูปที่สามารถนำมาใช้งานได้ทันที`

2. THE Content_Formatter SHALL คงภาษาไทยในส่วนอธิบายเนื้อหาและภาษาอังกฤษสำหรับ technical term, ชื่อ method, และ code

3. THE Content_Formatter SHALL คงส่วนที่มีรูปแบบเป็นทางการอยู่แล้ว เช่น ตาราง (table), bullet point, code block โดยไม่เปลี่ยนโครงสร้าง

4. IF ข้อความมีลักษณะเป็นทางการและเหมาะสมแล้ว, THEN THE Content_Formatter SHALL คงข้อความนั้นไว้โดยไม่แก้ไข

---

### Requirement 8: จัดการ Live_Code Folder

**User Story:** As an instructor, I want the Live_Code notebooks to be organized within each topic folder, so that live coding demonstrations are co-located with the relevant lesson content.

#### Acceptance Criteria

1. THE Restructurer SHALL ย้าย notebook ใน `Live_Code/` ไปยัง `Live_Code/` subfolder ของ Topic_Folder ที่ตรงกัน

2. THE Restructurer SHALL ใช้การแมปไฟล์ Live_Code ดังนี้:

   | ไฟล์เดิม | Topic_Folder เป้าหมาย |
   |---|---|
   | `Live_Code/00_Introduction.ipynb` | `01 Python Basics/Live_Code/` |
   | `Live_Code/01_DataType_and_Variable.ipynb` | `02 Data Types and Variables/Live_Code/` |
   | `Live_Code/02_List.ipynb` | `03 Data Structures/Live_Code/` |
   | `Live_Code/03_Tuple.ipynb` | `03 Data Structures/Live_Code/` |
   | `Live_Code/04_If_Else.ipynb` | `04 Control Flow/Live_Code/` |
   | `Live_Code/05_While.ipynb` | `04 Control Flow/Live_Code/` |
   | `Live_Code/06_For_Loop.ipynb` | `04 Control Flow/Live_Code/` |
   | `Live_Code/07_Dictionary_and_Set.ipynb` | `03 Data Structures/Live_Code/` |
   | `Live_Code/08_Function copy.ipynb` | `05 Functions/Live_Code/` |
   | `Live_Code/09_String_Advanced.ipynb` | `06 Advanced Topics/Live_Code/` |
   | `Live_Code/10_List_Comprehension.ipynb` | `06 Advanced Topics/Live_Code/` |
   | `Live_Code/11_File_IO_and_Error_Handling.ipynb` | `06 Advanced Topics/Live_Code/` |
   | `Live_Code/12_NumPy_and_Scipy.ipynb` | `07 Data Science/Live_Code/` |

3. THE Restructurer SHALL ไม่เปลี่ยนแปลงเนื้อหาภายในไฟล์ Live_Code ใดๆ เพียงแค่ย้ายตำแหน่งไฟล์เท่านั้น

---

### Requirement 9: จัดการไฟล์พิเศษที่ root

**User Story:** As an instructor, I want special files such as the cheat sheet and exercise answer key to be placed in a logical location, so that students can access them as course-wide reference materials.

#### Acceptance Criteria

1. THE Restructurer SHALL สร้างโฟลเดอร์ `00 Course Overview/` สำหรับเก็บไฟล์ที่ใช้ตลอดคอร์ส

2. THE Restructurer SHALL ย้ายไฟล์ต่อไปนี้ไปยัง `00 Course Overview/`:
   - `Python_Cheat_Sheet.ipynb`
   - `เฉลยแบบฝึกหัด_ทุกบท.ipynb`

3. THE Restructurer SHALL เปลี่ยนชื่อ `Python_Cheat_Sheet.ipynb` เป็น `python-cheat-sheet.ipynb`

4. WHEN การดำเนินการย้ายไฟล์ทั้งหมดเสร็จสมบูรณ์แล้ว, THE Restructurer SHALL ตรวจสอบว่า root directory ไม่มี notebook ไฟล์ใดหลงเหลืออยู่อีก (ยกเว้น `.kiro/` และ `.git/`) และ IF พบ notebook ไฟล์ใดใน root หลังการย้าย, THEN THE Restructurer SHALL รายงาน error และถือว่าการดำเนินการล้มเหลว
