# Memory — PO Tracker Project

> ## 📍 session ใหม่: อ่าน [`docs/STATUS.md`](docs/STATUS.md) ก่อน
> **เช็คลิสต์งาน (เสร็จ/ค้าง + ปัญหา·วิธีแก้·เสร็จยังไง·สำคัญยังไง) → [`task.md`](task.md)** — toun สั่ง 2026-09-28 ให้มีไว้ดูทุกงาน
> ตอนนี้อยู่ตรงไหน · ต้องทำอะไรต่อ เรียงลำดับ · อะไรบล็อกอะไร
> ไฟล์นี้เก็บ **กฎ · bug log · decision log** ไว้เปิดดูตอนต้องการ ไม่ต้องอ่านทั้งไฟล์

## เจ้าของโปรเจค (Boss)
| | |
|---|---|
| **ชื่อ** | toun (tounzx2@gmail.com) |
| **บทบาท** | เจ้าของโรงงานพ่นสีชิ้นส่วนยานยนต์ ABS/PP |
| **พื้นฐาน tech** | ศูนย์ — ไม่เคยเขียน code ไม่เคยเป็น developer มาก่อนเลย |
| **สไตล์การสื่อสาร** | ตรงไปตรงมา วิเคราะห์เป็นข้อ สรุปท้าย |

## วิธีคุยกับ toun
- **ใช้ศัพท์เทคนิคได้** แต่ถ้าถามต้องอธิบายละเอียดทีละขั้น ไม่ข้ามขั้นตอน
- อธิบายเหมือน pitch ลูกค้า — เข้าใจง่าย ทำตามได้ทันที
- ไม่สมมติว่ารู้แล้ว เช่น ถ้าบอกให้ "deploy" ต้องอธิบายทุก step
- ถ้าทำได้เองเลย → ทำให้เลย ไม่ต้องรออธิบาย

### 🔗 กฎถาวร — แนบลิงก์ทุกครั้ง (toun สั่ง 2026-08-14)
**ทุกครั้งที่รายงานว่างานเสร็จ / deploy แล้ว / มีอะไรให้ดู ต้องแนบลิงก์เปิดใช้งานมาด้วยเสมอ ไม่ต้องรอให้ถาม**

| หน้า | ลิงก์ |
|---|---|
| 📦 คลังสต๊อก | `https://tounst.github.io/po-tracker/stock.html` |
| 🏭 ERP หน้าแรก | `https://tounst.github.io/po-tracker/erp.html` |
| 📋 PO Tracker (เลือกให้อัตโนมัติ) | `https://tounst.github.io/po-tracker/` |
| 📋 PO — PC | `https://tounst.github.io/po-tracker/po-desktop.html` |
| 📋 PO — มือถือ | `https://tounst.github.io/po-tracker/po-mobile.html` |
| 💻 โค้ดบน GitHub | `https://github.com/tounST/po-tracker` |

ถ้า bump cache ต้องบอกด้วยว่า **ต้องปิดแอปเปิดใหม่ 1 ครั้ง** + บอกวิธีเช็คว่าได้ตัวใหม่แล้ว

### Shortcut phrases (toun's shorthand)
- **"บันทึก"** / **"เขียนบันทึก"** / **"บันทึกเลย"** / **"จดลง"** / **"จดไว้"** → อัปเดต **`docs/STATUS.md` เป็นหลัก** + **`task.md`** (ย้ายงานที่เสร็จลงหมวดเสร็จแล้ว พร้อม 4 ข้อ: ปัญหา · แก้ยังไง · เสร็จยังไง · สำคัญเพราะ) + `CLAUDE.md` (กฎ/bug/decision ใหม่) + memory files ถ้ามี. ไม่ต้องถามว่าเขียนเรื่องอะไร — ดู context บทสนทนา
  **toun นิยามไว้ชัด (2026-09-25) ว่าต้องครบ 6 อย่างถึงจะเรียกว่าบันทึก:**
  1. ที่ผ่านมาทำอะไรไปแล้ว · 2. ต้องทำอะไรต่อ · 3. เหลืออะไรบ้าง
  4. **ไล่ลำดับความสำคัญ** · 5. **อะไร effect อะไร / บล็อกอะไร** · 6. **เขียนให้ session หน้าอ่านรู้เรื่อง**
  ❌ เขียนแค่ "วันนี้ทำอะไร" = **ยังไม่ครบ** toun ทักมาแล้วครั้งหนึ่ง
  ⚠️ **เช็คตัวเลขจากฐานข้อมูลจริงก่อนเขียนเสมอ** อย่าลอกของเก่า — เคยเกือบเขียนผิดว่า "สิทธิ์สต๊อกยังไม่เปิด" ทั้งที่ toun เปิดไปแล้ว

## ⚠️ กฎสำคัญ — ห้ามทำโดยเด็ดขาด

### 🗄️ Database / Backend
- **ห้ามสร้าง Google Apps Script ใหม่** — มี GAS อยู่แล้ว ให้แก้ไขใน project เดิมเท่านั้น
- **ห้ามสร้าง Google Sheet ใหม่** — มี Sheet อยู่แล้ว ชื่อ sheet คงที่ตามที่กำหนดใน GAS
- **ห้าม overwrite ข้อมูลใน Sheet** — ถ้าต้องแก้ GAS ให้วาง code ทับใน project เดิม แล้ว New Deployment เท่านั้น
- **ห้ามสร้าง Supabase project ใหม่** — ใช้ `rkdxbxtakvisroxelrvq` เดิมเท่านั้น
- **ห้ามเพิ่มค่า enum-like ใน code โดยไม่ migrate DB CHECK constraint** — BUG17 (`po_items_status_check`) และ BUG19 (`users_role_check`) เกิดจากเรื่องนี้ ถ้าเพิ่ม status/role ใหม่ ต้อง apply migration ขยาย constraint ก่อน ไม่งั้น silent fail

### 🌿 Git / Branch Management — **สำคัญมาก** (เรียนรู้จาก BUG22 + BUG23 incidents 2026-04-22)
- **Branch main = production** — ห้ามแก้ main โดยตรง ต้องผ่าน Dev / Dev-PC branch เสมอ
- **⚠️ เริ่มงานที่ branch ไหนต้องตรง platform**:
  - **Mobile fix/feature** (แก้ `po-mobile.html`) → commit ที่ **`Dev`** ก่อน
  - **PC/Desktop fix/feature** (แก้ `po-desktop.html`) → commit ที่ **`Dev-PC`** ก่อน
  - **Shared files** (CLAUDE.md, sw.js, manifest.json, index.html) → branch ไหนก็ได้ ตาม context ของงาน
  - หลัง commit ในต้น branch ที่ถูกต้องแล้ว → ตามด้วย merge ไป main + branch ที่เหลือ
- **⚠️ ห้าม push fix ไปแค่ branch เดียวแล้วจบ** — หลัง commit ต้อง merge ครบทั้ง 3 branches:
  ```
  main   = production (GitHub Pages serves จากตรงนี้)
  ERP    = ERP umbrella (erp.html)
  stock  = โมดูลคลังสต๊อก (stock.html)
  ```
  ⚠️ **branch `Dev` / `Dev-PC` ไม่มีอยู่ใน clone ปัจจุบันแล้ว** (2026-08-05) — โครงสร้างที่ใช้จริงคือ 3 อันข้างบน
  Fix ที่อยู่แค่ branch เดียว = user ยังเจอบัคใน production (BUG22 Android fix ติดอยู่ใน Dev 2 ชั่วโมงก่อนจะได้ไป main)
- **หลัง merge ทุก branch ต้องอยู่ที่ commit เดียวกัน** — verify ด้วย `git rev-parse main Dev Dev-PC origin/main origin/Dev origin/Dev-PC` ทั้ง 6 ต้องเท่ากัน
- **ห้ามสร้าง branch ใหม่โดยไม่จำเป็น** — ถ้าแก้ bug/feature ใช้ branch ที่มีอยู่แล้ว
- **ห้าม force push หรือ rewrite history บน main/Dev/Dev-PC** — ใช้ merge commit ปกติเท่านั้น
- **มี git hook กันไว้แล้ว** (`.githooks/pre-commit`, เปิดด้วย `git config core.hooksPath .githooks`) — commit ตรงบน `main`/`ERP`/`stock` จะถูกบล็อก ยกเว้น merge commit. เกิดจากเหตุจริง 2 ครั้งใน session 2026-08-10 ที่ commit หลุดลง main เพราะ branch drift ระหว่างขั้นตอน ครั้งหนึ่งขึ้น production โดยยังไม่ได้รีวิว
- **ก่อน commit ทุกครั้งให้ `git branch --show-current` ก่อน** และเวลาตรวจว่า "ไฟล์เดิมไม่ถูกแตะ" ต้องเทียบกับ commit ฐานก่อนเริ่มงาน ไม่ใช่ `HEAD~1` (ครั้งนั้น `HEAD~1..HEAD` เป็นคู่ที่มีแต่ไฟล์พรีวิว เลยขึ้นว่างเปล่าทั้งที่ commit ก่อนหน้าแตะไฟล์จริงไปแล้ว)

### 📦 PWA / Cache Management
- **ห้าม commit code ที่แก้ `po-mobile.html` / `po-desktop.html` / `manifest.json` โดยไม่ bump `sw.js` CACHE_NAME** — ถ้าไม่ bump → installed PWA จะเสิร์ฟ cached version เก่า → user ไม่ได้รับ fix เลย. BUG22 CLI fix ติดปัญหานี้จนต้องตาม bump เอง (v11→v12)
- **Cache version ปัจจุบัน**: `po-tracker-v63` — bump ทุกครั้งที่ modify cached files (ตอนนี้ cache: index / po-mobile / po-desktop / **erp** / **stock**)

### 🛠️ Development Discipline
- **ถ้าไม่แน่ใจ → ถามก่อนเสมอ อย่าสร้างอะไรใหม่เอง**
- **ห้าม hardcode role string check** (เช่น `user.role === 'admin'`) ถ้าไม่จำเป็น — ใช้ `hasPermission('...')` + PERMISSIONS matrix. เพิ่ม role ใหม่จะได้แก้ที่เดียว
- **ห้าม query derived state จาก cached column** (เช่น `WHERE po_status='Complete'`) — ใช้ in-memory `db.pos.filter(p => p.status === 'Complete')` เพราะ DB column อาจ drift stale (BUG20/21)
- **ห้ามใช้ `toISOString()` กับวันที่** — ต้องใช้ `localISO()` (UTC+7 timezone bug — BUG6)
- **ห้ามใช้ array index เป็น key สำหรับ selection state** — ต้องใช้ Supabase `_sbId` UUID (auto-refresh 30s แทนที่ array → index drift — BUG8)
- **ห้ามปล่อย catch block ให้ fallthrough** — error path ต้อง `return` หรือ `throw` explicit ไม่งั้น post-success cleanup รันต่อหลอก user (BUG22.3 silent data-loss)

### 📝 Documentation
- **ทุก bug fix ต้อง log ใน CLAUDE.md bug table** + เพิ่ม decision-log entry ถ้ามีเหตุผลเชิง architecture
- **memory files (~/.claude/projects/.../memory/) = cross-session context** — update `project_status_YYYY-MM-DD.md` เมื่อเสร็จ milestone สำคัญ

## โปรเจคปัจจุบัน — PO Tracker
| | |
|---|---|
| **URL (Production)** | https://tounst.github.io/po-tracker/po-mobile.html |
| **Repo** | https://github.com/tounST/po-tracker |
| **Stack (Production)** | GitHub Pages + Supabase (PostgreSQL) |
| **Stack (Legacy)** | Google Apps Script + Google Sheets (ไม่ใช้แล้ว เก็บเป็น backup) |
| **Branch main** | Production — ต่อ Supabase แล้ว (po-mobile.html ~3300 lines) |
| **GAS URL (Legacy)** | https://script.google.com/macros/s/AKfycbxIJ5kQPLI_zbRpf7eIDaADs68jBaY8IZLn5IkqeHOrkIGqD_Tz1lAUa5EXQbbdGNGU/exec |
| **GAS Version** | v4.6-REWORK-FLAG-2026-03-24 |

## Supabase (New Backend)
| | |
|---|---|
| **Project ID** | rkdxbxtakvisroxelrvq |
| **Project URL** | https://rkdxbxtakvisroxelrvq.supabase.co |
| **Anon Key** | eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJrZHhieHRha3Zpc3JveGVscnZxIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzQzMzM2MjgsImV4cCI6MjA4OTkwOTYyOH0.KvTaFrdXCERYl77hVt5x5_udMQn7YSy6GFdDoyu9bOU |
| **Region** | South Asia (Mumbai) — ap-south-1 |
| **Status** | ✅ Tables สร้างเสร็จ + ข้อมูลย้ายจาก GAS เรียบร้อย |

### Supabase Tables
| Table | หน้าที่ | แทน Google Sheet |
|---|---|---|
| `po_list` | PO headers (po_number, company, car_model, order_date, due_date, po_status, remark) | 📋 PO_LIST |
| `po_items` | ชิ้นงาน (part_name, color, status, rework flag, sent_date, bundle_po) — FK ไป po_list | 🔩 PO_ITEMS |
| `config` | Master lists dropdown (config_type: company/car_model/part_name/defect_reason/**stock_unit** — เพิ่ม 2026-09-26 พร้อมขยาย CHECK) | ⚙️ CONFIG |
| `users` | ผู้ใช้ + จุดงาน (role: admin/staff, station: all/receiving/production/shipping) | ใหม่ |
| `activity_log` | บันทึกว่าใครทำอะไรเมื่อไหร่ (action, target_type, detail JSONB) | ใหม่ |
| `po_items` (คอลัมน์ใหม่ 2026-08-10) | `qc_photo_url` (รูปหลักฐาน QC) · `qc_note` (หมายเหตุผู้ตรวจ) · `qc_defect_reasons text[]` (เลือกได้หลายเหตุผล — `qc_defect_reason` เดิมยังเก็บแบบต่อกันด้วย เพราะ po-mobile อ่านช่องเดิมอย่างเดียว) | — |
| `role_permissions` | Editable permission matrix (role, permission_key, allowed, updated_at, updated_by) — PK (role, permission_key) — seeded 50 rows = 5 roles × 10 flags · เพิ่ม `viewERP` 2026-08-13 (คุมการเข้า erp.html + stock.html) | ใหม่ 2026-04-23 |
| `stock_items` | วัสดุในคลัง — qty_current, **qty_min** (ห้ามต่ำกว่า), **qty_target** (ค่ากลาง), cost_per_unit (เฉลี่ยเคลื่อนที่), ministry_seq (**เลิกใช้ 2026-10-15** — เลขลำดับนับอัตโนมัติด้วย `lineNo()` แล้ว · ค่าเดิมเก็บไว้เผื่อต้องการเลขตายตัวกลับ) · **`express_code`** (2026-10-15: รหัสสินค้าใน Express · หลายวัสดุรหัสเดียวกันได้ = รวมยอดในไฟล์ส่งบัญชี) · **`report_group`** (2026-09-25: ชื่อกลุ่มรวมยอด เช่นเฉด 801/802 → 'สีจริง' · NULL = เดี่ยว) | ใหม่ 2026-08-05 |
| `stock_movements` | **ประวัติทุกการเคลื่อนไหว** — type (in/out/adjust/initial), qty, balance_after, **unit_cost**, ref_type/ref_id (ผูก PO), doc_no/supplier/photo_url, reverses_id | ใหม่ 2026-08-05 |

**⚠️ กฎของ stock (สำคัญ):**
- **ห้ามเขียน stock ตรง ๆ จาก client** — ต้องผ่าน `apply_stock_movement()` / `reverse_stock_movement()` ที่ล็อกแถว (`FOR UPDATE`) ไม่งั้นยอดหายเมื่อสองคนกดพร้อมกัน (BUG32)
- **`qty` ของ `adjust` = ยอดใหม่แบบสัมบูรณ์ ไม่ใช่ส่วนต่าง** — อ่านย้อนหลังต้องคำนวณจาก `balance_after` chain (BUG34)
- **`reset_stock_baseline()` = ฟังก์ชันเดียวที่ลบ ledger ได้** — admin เท่านั้น (hardcode `role`, **ไม่มี permission flag ให้เปิดให้ใคร**) · ต้องส่ง `p_confirm='RESET-STOCK'` ไม่งั้น `RAISE EXCEPTION` · client ดาวน์โหลด Excel สำรองให้ก่อนเสมอ ถ้าสำรองไม่สำเร็จจะไม่ล้าง
- **นับสต๊อกทั้งคลัง ใช้ `apply_stock_movement` type `adjust` วนทีละแถว** ไม่ใช่ฟังก์ชันใหม่ — ประวัติเดิมอยู่ครบ และแถวที่ชนกับคนอื่นจะพลาดตัวเดียว ไม่ล้มทั้งชุด
- Storage bucket `stock-docs` เก็บรูปใบส่งของ (ย่อ 1400px/JPEG q0.72 ฝั่ง client)
- **Supabase free tier หลับเองเมื่อไม่มีคนใช้** — **เกิดแล้ว 3 ครั้ง** (2026-07-30 หลังเงียบ 3 เดือน · 2026-08-25 · 2026-09-25 หลังเงียบ 2 สัปดาห์) ถ้าต่อไม่ติดให้เช็ค `status`: `INACTIVE` = หลับ ต้อง `restore_project` แล้วรอ ~30 วิ จน `ACTIVE_HEALTHY`. **ระหว่างหลับ = ทั้ง PO Tracker และคลังสต๊อกใช้ไม่ได้เลยทุกเครื่อง** คนงานจะเห็นหน้าล็อกอินค้างหรือโหลดไม่ขึ้น — ไม่ใช่แค่ปัญหาของ session ที่กำลังทำงาน. **เช็คทุกครั้งที่เปิด session ใหม่ก่อนจะสรุปว่าอะไรพัง** และถ้าเริ่มใช้จริงทุกวันแล้วปัญหานี้จะหายไปเอง (มีคนเข้าทุกวัน = ไม่หลับ)

### Supabase Connection Code (ใช้ใน po-mobile.html)
```javascript
const SUPABASE_URL = 'https://rkdxbxtakvisroxelrvq.supabase.co';
const SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJrZHhieHRha3Zpc3JveGVscnZxIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzQzMzM2MjgsImV4cCI6MjA4OTkwOTYyOH0.KvTaFrdXCERYl77hVt5x5_udMQn7YSy6GFdDoyu9bOU';
// ใช้ supabase-js CDN: https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2
```

## ไฟล์สำคัญ (อยู่ใน repo root)
| ไฟล์ | หน้าที่ |
|---|---|
| `task.md` | 🆕 **เช็คลิสต์งาน** — ค้างอยู่ (เรียงความสำคัญ) + เสร็จแล้ว · ทุกงานมี ปัญหา/แก้ยังไง/เสร็จยังไง/สำคัญเพราะ · **งานเสร็จทุกครั้งต้องอัปเดต** |
| `erp.html` | 🆕 **ERP Dashboard** — เมนูใหญ่ครอบทุกหมวด (ออฟฟิศใช้) มือถือ + PC |
| `stock.html` | 🆕 **คลังสต๊อก** — ledger, ต้นทุน, รายเดือน, สิทธิ์, รายงานกระทรวง |
| `docs/ERP-STOCK.md` | 🆕 **บันทึกบริบท ERP/สต๊อกฉบับเต็ม — session ใหม่อ่านไฟล์นี้ก่อน** |
| `docs/BACKUP.md` | 🆕 **สำรองข้อมูล + วิธีกู้คืน + กฎเรื่องกุญแจ** |
| `db/*.sql` | 🆕 บันทึก migration ที่ apply เข้า Supabase จริง |
| `po-mobile.html` | แอปหลัก — single-file PWA ทั้ง HTML/CSS/JS |
| `sw.js` | Service Worker — cache v5 + offline |
| `manifest.json` | PWA — install เป็นแอปบนมือถือได้ |
| `po-tracker-gas.js` | GAS backend code — copy วางใน Apps Script Editor |
| `gas-code-to-paste.txt` | สำเนาของ po-tracker-gas.js สำหรับ copy วาง |
| `docs/superpowers/specs/` | Design specs สำหรับฟีเจอร์ที่ brainstorm แล้ว |

## สถานะชิ้นงาน (Item Statuses)
- 4 สถานะหลัก: **รับของแล้ว, กำลังผลิต, เตรียมส่ง, ส่งแล้ว**
- **"กลับมาแก้ไข"** = toggle flag แยกจากสถานะ (rework: true/false)
  - เปิด toggle → badge แสดง "🔁 แก้ไข" + สถานะปัจจุบัน เช่น "🔁 แก้ไข 🔄 กำลังผลิต"
  - เก็บใน Google Sheet column K ของ 🔩 PO_ITEMS (Y/ว่าง)
- 4 สถานะ PO (คำนวณอัตโนมัติ): Order, In progress, Partial Send, Complete

## Google Sheet Structure
| Sheet | หน้าที่ |
|---|---|
| `📋 PO_LIST` | PO headers (8 columns: A-H) |
| `🔩 PO_ITEMS` | Item details (11 columns: A-K, K=rework flag) |
| `⚙️ CONFIG` | Master lists (บริษัท, รุ่นรถ, ชิ้นงาน) |
| `📊 DASHBOARD` | สรุปภาพรวม (GAS เขียนอัตโนมัติ) |
| `📦 Archive_YYYY_MM` | Archive รายเดือน |

## Bugs ที่แก้ไปแล้วทั้งหมด
| Bug | สถานะ |
|---|---|
| BUG1: fetchFromSheet race condition | ✅ Fixed |
| BUG2: deletePO no rollback | ✅ Fixed |
| BUG3: fixDateStr timestamp | ✅ Fixed |
| BUG4: plain text password → SHA-256 | ✅ Fixed |
| BUG5: PWA manifest + SW registration | ✅ Fixed |
| Chrome ERR_TOO_MANY_REDIRECTS | ✅ Fixed (JSONP → fetch + credentials:omit) |
| sw.js chrome-extension scheme error | ✅ Fixed |
| Complete PO แสดง "เลยกำหนด X วัน" | ✅ Fixed → แสดง "✅ ส่งครบแล้ว" |
| Archive detail แสดง "ไม่มีข้อมูล" | ✅ Fixed → rewrite parser ใช้ PO-ID pattern matching |
| Archive ข้อมูลซ้ำเมื่อกดปุ่มหลายครั้ง | ✅ Fixed → dedup check ก่อนเขียน |
| BUG6: วันที่เลื่อน ±1 วัน (timezone) | ✅ Fixed (2026-04-10) → เปลี่ยน toISOString() เป็น localISO() ทุกจุด |
| BUG7: Save bar บังข้างล่าง scroll ไม่ได้ | ✅ Fixed (2026-04-20) → body.has-save-bar padding ขยาย 170px |
| BUG8: QC Pass/Fail "เลือกชิ้นงานก่อน" หลัง auto-refresh | ✅ Fixed (2026-04-20) → เก็บ selection ด้วย `_sbId` แทน array index (index เพี้ยนเมื่อ db.items ถูก refresh ทุก 30 วิ) |
| BUG9: QC Pass/Fail เขียน DB ทันทีแล้ว switchTab | ✅ Fixed (2026-04-20) → Pass/Fail เป็นแค่ stage decision, บันทึกผ่าน main save bar path เดียว |
| BUG10: Item selection ghost-click/hang บนมือถือ | ✅ Fixed (2026-04-20) → inline onclick → data-sbkey + event delegation; touch-action: manipulation |
| BUG11: Save bar ค้าง "บันทึก N ชิ้น" หลัง save เสร็จ | ✅ Fixed (2026-04-20) → hide `.show` + body.has-save-bar ทั้งใน saveUpdate + openPoItems |
| BUG12: Archive แล้ว Update tab ยังโชว์ PO ที่ archive | ✅ Fixed (2026-04-20) → `await loadFromSupabase()` + assign db + renderDashboard หลัง archive/unarchive |
| BUG13: QC panel ค้างโชว์เมื่อเปิด PO อื่น | ✅ Fixed (2026-04-20) → backToPoList ล้าง qc-panel display + qc-decision .selected + qc-fail-detail ครบ |
| BUG14: ปุ่ม + Add PO ไม่อยู่กลางเมื่อบาง role | ✅ Fixed (2026-04-20) → CSS `order` split tabs ซ้าย/ขวา รอบ primary ตาม visible count |
| BUG15 (PC): Detail page หน้าเปล่าเวลาเปิด PO | ✅ Fixed (2026-04-21) → ลืมเพิ่ม `<section id="page-detail">` ใน HTML body ทำให้ `getElementById` คืน null |
| BUG16 (PC): Auto-refresh ทุก 30 วิ ทำให้ Detail เปลี่ยนเป็น "ไม่พบ PO" mid-edit | ✅ Fixed (2026-04-21) → pass currentRouteParams เข้า render + skip re-render ถ้ามี active edit state |
| BUG17 (PC+Mobile): CHECK constraint `po_items_status_check` ไม่มี 'QC/เตรียมส่ง' → QC Pass save fail | ✅ Fixed (2026-04-21) DB migration `fix_po_items_status_check_allow_qc_prefix` — รองรับทั้ง mobile + desktop ที่เคย silent fail |
| BUG18 (PC): Save error แสดงแค่ชื่อชิ้นงาน ไม่บอกสาเหตุ | ✅ Fixed (2026-04-21) → surface error.message + code + details + hint ใน toast + console |
| BUG19 (PC+Mobile): CHECK constraint `users_role_check` ไม่รู้จัก 'office' → save user เป็น Office role fail | ✅ Fixed (2026-04-22) DB migration `allow_office_role_in_users_check` — เพิ่ม 'office' ใน allowed values. บทเรียนซ้ำ BUG17: เพิ่มค่า enum-like ใน code ต้อง sync กับ DB CHECK constraint ทุกครั้ง |
| BUG20 (PC): po_status ไม่ sync กับ items → PO ที่ส่งครบแล้วยังขึ้น "ส่งบางส่วน" และไม่ย้ายไป tab "เสร็จแล้ว" | ✅ Fixed (2026-04-22) → desktop's `saveDetailUpdate` + `qcCommit` เขียน `po_items` อย่างเดียว ไม่เคย recompute `po_list.po_status` (mobile มี `syncPOStatuses` แต่ desktop ไม่มี). แก้โดยเพิ่ม `computePoStatusFromItems()` ใน `loadFromSupabase` → ทุก load/refresh จะคำนวณ status สดจาก items + push drift กลับ DB fire-and-forget. Self-healing — DB ที่ stale จากการ save ของ desktop version เก่าจะได้รับ update เมื่อ client โหลดใหม่ |
| BUG21 (PC+Mobile): Archive ไม่ทำงาน — desktop ไม่มีปุ่ม, mobile ปุ่มมีแต่ miss PO ที่ po_status drift | ✅ Fixed (2026-04-22) → (1) desktop: เพิ่ม `archiveNow()` handler + action card ที่หัว renderArchive แสดงจำนวน PO รอ archive + ปุ่ม "Archive ตอนนี้" (hide สำหรับ role ไม่มี `archive` perm, disabled ถ้าไม่มี pending). (2) mobile: `manualArchive` เดิม query `WHERE po_status='Complete'` → miss PO ที่ drift → เปลี่ยนเป็น filter `db.pos` in-memory (fresh หลัง syncPOStatuses) + ใช้ `_sbId` เป็น key สำหรับ UPDATE |
| BUG22 (Mobile/Android): Save ไม่ติด + Add PO ไม่ได้บน Android Chrome | ✅ Fixed (2026-04-22) → (1) status-opt divs: `onclick` ยิงไม่ตรงบน Android → เพิ่ม `ontouchstart="event.preventDefault();selectStatus(...)"` + `touch-action: manipulation` ใน CSS. (2) searchable dropdown (company/car/part): `mousedown` ยิงหลัง input's `blur` บน mobile → hidden.value ว่าง → form validation ล้ม → เปลี่ยนเป็น `touchstart` (preventDefault กัน blur) + `click` (desktop fallback). (3) `saveUpdate()` catch block ไม่มี `return` → error แล้ว toast แล้ว reset form ต่อ ทำให้ user นึกว่า save สำเร็จ → เพิ่ม `return` หลัง toast |
| BUG23 (Mobile + PC cross-device): เปิด Add PO / Create PO บนอีกเครื่อง เลข auto PO เป็น `PO-YYMMDD-01` ซ้ำกับที่เครื่องอื่นสร้างไปแล้ว + ปุ่ม save เหมือนกดไม่ติด | ✅ Fixed (2026-04-22) → root cause เดียว: mobile's `autoNextPO()` + desktop's `nextPONumber()` filter จาก `db.pos` in-memory ที่ load ตอน login/refresh-30s → stale เมื่อเครื่องอื่น push PO ใหม่ระหว่างนั้น. **Mobile** (`po-mobile.html`): (1) `initAddPOTab()` กลายเป็น async + `await loadFromSupabase()` ก่อน compute autoNextPO. (2) `savePO()` เพิ่ม fresh refresh ก่อน INSERT เพื่อจับ race → ถ้าซ้ำ auto-regen เลขใหม่ + toast. (3) `touch-action: manipulation` ใน `.btn` CSS. **Desktop** (`po-desktop.html` — parity fix): (1) `renderCreate()` เป็น async + refresh DB ก่อน `initCreateState()` (เฉพาะตอน `!createState` เพื่อไม่ wipe ฟอร์มที่กำลังกรอก). (2) `submitCreate()` pre-INSERT refresh + auto-regen id ใน `createState` ถ้าซ้ำ + re-render |
| BUG24 (Mobile): scroll dropdown รุ่นรถ/บริษัทไม่ได้ — touchstart ยิงเลือก item แทนที่จะเลื่อน | ✅ Fixed (2026-04-22) → BUG22 fix (touchstart + preventDefault เลือก item ทันที) ทำให้ scroll ไม่ได้. แก้โดยเปลี่ยนเป็น event delegation ที่ `.sdropdown-list` + movement threshold: เก็บ touch start coords → เช็คใน touchend, ถ้าขยับ > 8px หรือนานกว่า 500ms = scroll/long-press (ไม่ commit), ถ้า static tap = commit selection |
| BUG25 (Mobile): ปุ่มบันทึก PO ใหม่เหมือนกดไม่ติด/drift ต้องกดตรงอื่นถึงโดน | ✅ Fixed (2026-04-22) → input blur มี `setTimeout(150ms)` ก่อนซ่อน dropdown list → ในช่วง 150ms นั้น dropdown ยังทับปุ่ม save → tap แรกโดน dropdown item. แก้โดยเพิ่ม `pointerdown` listener ที่ document: ถ้า list เปิดอยู่ + tap outside input/list → ซ่อน list ทันที (sync) |
| Feature (Mobile + PC): Admin delete PO จาก list row | ✅ 2026-04-22 → Mobile: เพิ่ม `.po-card-del-btn` (trash icon) มุมขวาบนของทุก PO card ใน Dashboard + Update tab, gate ด้วย `.role-admin-only` class. Reuse existing `deletePO()` function. `event.stopPropagation()` กัน card click. PC: เพิ่ม `.td-del-btn` ในคอลัมน์สุดท้ายของ PO list table, inline admin check (`currentUser.role === 'admin'`), หา `deletePoFromList(sbId, poNumber, ...)` ใหม่ที่ใช้ `_sbId` เป็น stable key (BUG8 pattern) |
| BUG26 (Mobile): แก้ไข PO เดิมแล้วรายการชิ้นงานว่าง + กดเพิ่มชิ้นงานไม่ได้ | ✅ Fixed (2026-04-23) → `addItemRow(prefillPart, prefillColor, sbId)` ไม่มี parameter `prefillModel` แต่ใน body ใช้ตัวแปรนั้น → ReferenceError ตอน loop prefill items เก่า → ทั้งฟังก์ชัน throw กลางทาง → list ว่าง + ปุ่มตาย. แก้ตรง signature: `addItemRow(prefillPart, prefillColor, sbId, prefillModel)`. บทเรียน: feature migration (car_model per-item) ต้อง grep callsite ทั้งหมดที่เรียก helper นั้น — silent ReferenceError ไม่แสดง error UI ทำให้ debug ลำบาก |
| BUG27 (Mobile): สร้าง PO ใหม่แล้ว ช่องหมายเหตุ + วันครบกำหนดค้างค่าเก่าจาก PO ก่อน | ✅ Fixed (2026-04-23) → `initAddPOTab()` reset เฉพาะ company/car/part/color/qty ไม่แตะ `#add-remark` + `#add-due` → ค่าเก่าเหลือติดฟอร์ม, ถ้า user ไม่สังเกตจะ save ค่าเก่าลง DB. เพิ่ม 2 บรรทัดใน always-reset block. บทเรียน: Every form field ที่ไม่มี `{required}` ต้องถูก list ใน init/reset path ด้วย — defaults ของ HTML element หลัง submit เก็บเหมือน react controlled inputs |
| BUG28 (Mobile): หน้าเด้งไปมาตอน auto-refresh ทุก 30 วิ + ปุ่ม + Add PO กดไม่ค่อยติดบน Android | ✅ Fixed (2026-04-24) → **Auto-refresh (Option B smart re-render)**: เพิ่ม `isUserBusy()` guard check 7 เงื่อนไข (selectedItems > 0 / dropdown open / focused input / stackedItems > 0 / editPoId set / save bar up / modal open) — ถ้า busy skip tick ทั้งหมด. เพิ่ม `getActiveTabName()` → renderDashboard/renderUpdatePoList ทำเฉพาะ tab ที่ user เห็น. ก่อนหน้านี้รันทุกตัวทุกรอบ → layout shift ใต้นิ้ว user. **Touch fix**: `.tabnav button` ไม่มี `touch-action: manipulation` → Android เสีย 300ms รอ double-tap-zoom ตัดสิน → ปุ่ม + รู้สึกหน่วง. เพิ่ม `touch-action` + `-webkit-tap-highlight-color` terracotta tint เป็น feedback |
| BUG29 (Mobile): Add PO tab ต้องรอ network จบก่อนเห็นฟอร์มเริ่มใหม่ (Android 4G 1-2s) | ✅ Fixed (2026-04-24) → `initAddPOTab()` เดิม `await loadFromSupabase()` **ก่อน** reset form → ช่วง network user เห็น form ของ PO ก่อน → tap + ซ้ำเพราะนึกว่าไม่ติด. แก้โดย paint form ทันทีจาก cached db, ยิง refresh เป็น IIFE background, ถ้า PO# ที่ auto-gen เปลี่ยน + ยังเป็น format อัตโนมัติ (regex `/^PO-(?:\d{2}\/\d{2}\/\d{2}|\d{6})-\d+$/`) ค่อย patch. BUG23 collision ยังกัน 2 ชั้น: savePO มี pre-INSERT re-fetch + auto-regen ถ้าซ้ำ |
| BUG30 (PC): กดสร้าง PO ใหม่บน desktop แล้ว toast "PO Number ต้องขึ้นต้นด้วย PO-" ทั้งที่ field มีค่า `PO-DD/MM/YY-NN` ถูกต้อง | ✅ Fixed (2026-04-24) → `submitCreate` ใช้ regex `/^PO-[\w-]+$/i` ที่ `\w` = `[A-Za-z0-9_]` — **ไม่อนุญาต `/`**. PO format ปัจจุบันเป็น Buddhist year `PO-27/04/69-01` มี slash → regex fails → toast warning + return ไม่ save. drift ตั้งแต่ 2026-04-23 (commit `9ec93f5` เปลี่ยน format) แต่ลืม update validation. แก้: เปลี่ยนเป็น `/^PO-.+$/` รองรับ slash + custom format ลูกค้า (เช่น `PO-CUST/2025-Q1`) + เพิ่ม `.trim()` กัน paste มี whitespace. Mobile ไม่เจอเพราะ `savePO` ไม่ได้เช็ค format regex (เช็คแค่ non-empty). บทเรียน: เวลาเปลี่ยน format ของ field ต้อง grep validation regex ทุกที่ที่ใช้ field นั้นด้วย — schema/format มี 2 layer (DB + client validation) ต้อง sync เหมือน BUG17/19 (DB CHECK constraint vs code values) |
| BUG31 (Stock): CHECK constraint `stock_movements_movement_type_check` ไม่มี `'initial'` → เปิดวัสดุใหม่พร้อมยอดตั้งต้น insert ล้มเงียบ | ✅ Fixed (2026-08-05) → ขยาย constraint เป็น in/out/adjust/**initial**. **ซ้ำรอย BUG17 + BUG19 เป็นครั้งที่ 3** — เพิ่มค่า enum-like ใน code ต้อง migrate DB CHECK ทุกครั้ง |
| BUG32 (Stock): **ยอดหายเมื่อสองคนเบิกพร้อมกัน** (lost update) | ✅ Fixed (2026-08-05) → เดิม client อ่าน `qty_current` เข้าหน่วยความจำ คำนวณยอดใหม่ แล้วเขียนทับ สองคนกดในวินาทีเดียว = อ่านยอดเดิมทั้งคู่ เขียนค่าเดียวกันทั้งคู่ → การเบิกครั้งหนึ่งหายไปเงียบ ๆ. แก้โดยย้ายทั้งหมดเข้า `apply_stock_movement()` ที่ล็อกแถว `FOR UPDATE` → อ่าน+เขียน ledger+เฉลี่ยราคา+อัปเดตยอด ในทรานแซกชันเดียว. ทดสอบ: 100−10−10+80@60 = 160 คงเหลือ เฉลี่ย 55 ✅ |
| BUG33 (Stock): ปุ่มรับเข้า/เบิกออก/**ปรับยอด** ไม่เช็คสิทธิ์เลย ใครล็อกอินได้ก็แก้สต๊อกได้ | ✅ Fixed (2026-08-05) → เพิ่ม flag `stockIn`/`stockOut`/`stockAdjust`/`stockReverse`/`viewStockDocs` ค่าเริ่มต้น admin เท่านั้น + แท็บ 🔐 สิทธิ์ ให้ toun เปิดให้คนอื่นเองได้. ปรับยอดคือจุดที่ของหายได้โดยไม่มีใครรู้ จึงควรจำกัด |
| BUG34 (Stock): อ่าน `qty` ของรายการ `adjust` เป็นส่วนต่าง ทั้งที่มันเก็บ**ยอดใหม่แบบสัมบูรณ์** → การนับสต๊อกกลายเป็นการซื้อเข้า | ✅ Fixed (2026-08-05) → นับสต๊อกจาก 170→140 เคยขึ้นเป็น **+1,400 บาท** แทนที่จะเป็น **−300**. แก้โดยคำนวณส่วนต่างจาก `balance_after` chain ซึ่งเป็นฟิลด์เดียวที่มีความหมายเหมือนกันทุกแถว + ตัด query ซ้ำออก 1 ตัว |
| BUG35 (Stock): ช่อง "รับเข้า"/"ใช้ไป" รายเดือน เติมเครื่องหมายลบดื้อ ๆ → ยอดติดลบแสดงเป็น `−-12` | ✅ Fixed (2026-08-10) → ยอดสุทธิรายเดือนติดลบได้จริงเมื่อ**ยกเลิกรายการข้ามเดือน** (เบิกเดือนนี้ ยกเลิกเดือนหน้า). เดิมโค้ดเขียน `'−' + fmtNum(v)` โดยไม่ดูเครื่องหมายของ `v`. แก้ด้วย `signedIn()` / `signedOut()` — เดือนที่คืนของมากกว่าเบิกจะขึ้นเป็น `+` ตามความจริง |
| BUG36 (PC, ตัวเอง): คอมเมนต์ CSS ที่ผมเขียนมี `*/` อยู่ข้างใน (จากชื่อ path `modernist-*/styles.css`) → คอมเมนต์ปิดก่อนกำหนด กลืน declaration ถัดไปหายทั้งบรรทัด | ✅ Fixed (2026-08-10) → `--m-n100` (สีพื้นการ์ด) หายไปตัวเดียว ทำให้**ทุกแผงใน ERP หน้าแรกกลายเป็นโปร่งใส** จับได้ตอน probe `getPropertyValue()` คืนค่าว่าง ทั้งที่บรรทัดประกาศอยู่ครบ. บทเรียน: อย่าใส่ glob path ที่มี `*/` ลงในคอมเมนต์ CSS — และเวลาสงสัยว่า CSS ไม่ทำงาน ให้ probe ค่า computed จริง อย่าเชื่อว่าเห็นบรรทัดแล้วแปลว่ามันถูก parse |
| BUG46 (stock, ตัวเอง — **production ล่ม ~20 นาที**): กดรับเข้า/เบิกออกไม่ได้เลยทั้งระบบ ขึ้น `Could not choose the best candidate function` | ✅ Fixed (2026-08-14) migration `drop_stale_apply_stock_movement_overload` → ตอนเพิ่ม `p_created_at` (บันทึกย้อนหลัง) ผมใช้ `CREATE OR REPLACE` **แต่ `CREATE OR REPLACE` แทนที่เฉพาะฟังก์ชันที่ signature ตรงเป๊ะเท่านั้น** เพิ่มพารามิเตอร์ = สร้างฟังก์ชันตัวใหม่ → มี 2 ตัวซ้อน ทั้งคู่รับ 10 named args ที่ปุ่มส่งมา (ตัวที่ 11 มี default) → PostgREST เลือกไม่ได้ ตอบ **PGRST203 ทุกครั้ง**. **ซ้ำรอยกับดักที่ migration เมื่อวานเพิ่งลบ overload 7 args ทิ้งเพื่อเลี่ยง — และคอมเมนต์ตรงนั้นเขียนคำว่า PGRST203 ไว้ด้วยซ้ำ** เขียนเตือนไว้เฉย ๆ ไม่พอ เพราะไม่มีอะไรตรวจ. **ทำไม test จับไม่ได้:** ชุดทดสอบขับ UI ผ่าน shim ที่ resolve `rpc()` ด้วยชื่อฟังก์ชันอย่างเดียว — ปัญหา overload มีเฉพาะใน PostgREST จริง เทสต์บนเบราว์เซอร์ไม่มีทางเห็น. **กฎใหม่: ทุกครั้งที่แก้พารามิเตอร์ของ DB function ต้อง `select oid::regprocedure from pg_proc where proname='<fn>'` แล้วยืนยันว่าเหลือแถวเดียว · เพิ่มพารามิเตอร์ = DROP แล้ว CREATE ห้ามใช้ CREATE OR REPLACE** |
| BUG47 (stock, มือถือ): ช่องวันที่ "เลือกช่วง" ในแท็บรายวันเป็น input ดิบของเบราว์เซอร์ สูงแค่ 21px + ตัดบรรทัดเกะกะบนจอ 320px | ✅ Fixed (2026-09-25) → style ของ `.period-bar` อยู่**ใน media query ของ PC เท่านั้น** มือถือเลยไม่ได้อะไรเลย. ย้ายออกมาใช้ทุกขนาดจอ + รองรับ `input[type=date]` + `min-height: var(--touch-min)` + จอ ≤430px วางเป็น grid 2 แถว. **เจอจาก audit อัตโนมัติ 3 ขนาดจอ** (320/360/390) ที่ไล่วัดขนาดทุกปุ่ม |
| BUG48 (stock, มือถือ): ชื่อแท็บตัดกลางคำ "ผู้ / ดูแล", "คลัง / ปัจจุบัน" 3 บรรทัด บนจอ 320-360px | ✅ Fixed (2026-09-25) → 4 แท็บเรียงแถวเดียวไม่พอที่ ข้อความเลยพับตามใจเบราว์เซอร์ซึ่งตัดภาษาไทยผิดที่. แยก emoji/ข้อความเป็น `.vs-ic`/`.vs-lb` · ข้อความ `nowrap` · ≤430px วาง icon บน ข้อความล่าง (วัดแล้ว "คลังปัจจุบัน" กว้าง 59px ในปุ่ม 68px ที่ 320px) · เพิ่ม `white-space: nowrap` ให้ `.mv-po` ด้วย (เลข PO ในประวัติหักที่ขีด "PO-/23/04/69-01") |
| BUG49 (stock): ปุ่ม "ยกเลิก" โผล่บนแถว **ยอดตั้งต้น** → กดแล้วยอดวัสดุนั้นกลายเป็น 0 | ✅ Fixed (2026-09-25) → `reverse_stock_movement` ไม่ได้กันแถว `initial` (อ่านผลจาก balance chain แล้วกลับด้านเฉย ๆ). ซ่อนปุ่มฝั่ง client (`canUndo && movement_type !== 'initial'`) — ยอดตั้งต้นผิดให้ใช้ **ปรับยอด** ที่เก็บประวัติ. ไม่ได้แก้ server เพราะไม่ใช่เรื่องสิทธิ์ (คนกดได้คือคนมี `stockReverse` อยู่แล้ว) แค่กันกดพลาด — **สำคัญหลังตั้งต้นใหม่ เพราะทุกวัสดุจะมีแถว initial ที่มีปุ่มนี้** |
| BUG38 (stock + erp + mobile): **toast เป็นแผ่นใสบังปุ่มถาวร** — ปุ่มบางปุ่มกดไม่ติดหลังมี toast ขึ้นครั้งแรก | ✅ Fixed (2026-08-13) → `#toast` ไม่มี `pointer-events: none` และ `toast()` ไม่เคยล้างข้อความทิ้ง → หลัง toast แรก div ยังกว้างเท่าข้อความเดิม ลอยอยู่ `z-index:9999` ที่ `bottom:40px` กลางจอ **ตลอดเวลา** ทั้งที่ `opacity:0` มองไม่เห็น → ทับปุ่มยืนยัน/บันทึกที่อยู่ท้าย modal พอดี. **จับได้จากการทดสอบบนจอมือถือ** (Playwright รายงาน `<div id="toast">รับเข้าเรียบร้อย</div> intercepts pointer events`) ไม่ใช่จากอ่านโค้ด. แก้ 1 บรรทัดใน `stock.html` + `erp.html` + `po-mobile.html` (po-desktop ใช้ `#toast-container` ที่มี `pointer-events:none` อยู่แล้ว). **น่าจะเป็นต้นเหตุเดียวกับอาการ "ปุ่มเหมือนกดไม่ติด" ที่เจอซ้ำ ๆ** |
| BUG39 (stock): **ยกเลิกรายการถูกนับเป็นการซื้อเข้า** — รายงานรายเดือน + รายงานกระทรวงบวมทั้งสองฝั่ง | ✅ Fixed (2026-08-13) → รายการยกเลิกถูกเขียนเป็น movement ตรงข้าม (ยกเลิกการเบิก = แถว `in`) ส่วน `buildMonthlySeries` แบ่งกระเป๋าจาก `movement_type` อย่างเดียว → "ยกเลิกการเบิก 40 กก." กลายเป็น "ซื้อเข้า 40 กก." **ซ้ำร้าย `loadAllMovements` ไม่ได้ select `id` กับ `reverses_id` มาด้วยซ้ำ** โค้ดจึงมองไม่เห็นว่าแถวไหนเป็นการยกเลิก. ผลจากการทดสอบ: เดือน ส.ค. รายงาน "ซื้อ 11,397 บาท" ทั้งที่ซื้อจริง 8,375 (**เกินจริง 27%**) · รายงานกระทรวงทินเนอร์ขึ้น รับ 210/ใช้ 140 ทั้งที่จริง 150/80 · ราคาต่อหน่วยที่รายงานก็เพี้ยนตาม (54.27 แทน 55.83). **สมการ ยอดยกมา+รับ−ใช้=คงเหลือ ยังบาลานซ์** ฟอร์มกระทรวงจึงผ่าน validation ทั้งที่ตัวเลขไม่จริง — จับด้วยตาไม่ได้เลย. แก้: select `id,reverses_id` เพิ่ม + `bucketTypeOf()` ชี้แถวยกเลิกกลับไปลงกระเป๋าของแถวต้นฉบับ (delta จาก balance chain มีเครื่องหมายอยู่แล้ว เลยกลายเป็นลบให้เอง) |
| BUG40 (stock): **มูลค่าคงคลังของเดือนที่ผ่านไปแล้วเปลี่ยนตามราคาวันนี้** | ✅ Fixed (2026-08-13) → `closingValue` คูณด้วย `stock_items.cost_per_unit` **ปัจจุบัน** ทุกเดือน → ซื้อของแพงวันนี้ มูลค่าปลายเดือน มิ.ย. ขยับตาม (ทดสอบ: มิ.ย. ควรเป็น 29,300 แต่ขึ้น 29,981 หลังซื้อล็อตใหม่). **เป็นข้อบกพร่องเดียวกับที่ decision log บอกว่าแก้ไปแล้ว** — คราวนั้นแก้แค่ค่า in/out (ตีตรา `unit_cost` ลงแถว) แต่ **ลืมยอดคงคลังปลายเดือน**. แก้: replay ค่าเฉลี่ยเคลื่อนที่จาก ledger ตามสูตรเดียวกับ server (`initial` ตั้งค่า · `in` ผสมใหม่ · `out`/`adjust`/แถวยกเลิก ไม่แตะ) เก็บเป็น `closingAvgByItem[item][month]` |
| BUG41 (stock): เบิกเกินยอดได้ไม่จำกัด → ยอดติดลบ + **ค่าเฉลี่ยราคาถูกล้างทิ้ง** | ✅ Fixed (2026-08-13) DB migration `block_negative_stock_balance` → ทดสอบเบิก 9,999 จากของที่มี 140 ผ่านฉลุย เหลือ −9,859. ที่อันตรายกว่าคือ **รับเข้าตอนยอดติดลบทำให้ราคาเฉลี่ยหาย** — สูตรผสมด้วย `GREATEST(qty_current,0)` = 0 → ยอด −300 @62.50 รับเข้า 100 @40 ได้เฉลี่ย **40 ถ้วน** ต้นทุนของเก่าหายเกลี้ยง. แถมรายงานกระทรวงพิมพ์ยอดคงเหลือติดลบ = ส่งไม่ได้. แก้: server `RAISE EXCEPTION 'INSUFFICIENT_STOCK:<ยอดที่มี>'` + client แจ้ง "เบิกได้ไม่เกิน N — ให้บันทึกรับเข้า หรือปรับยอดให้ตรงก่อน" (เดิมเป็น `confirm()` ที่กดผ่านได้). ปลอดภัยที่จะบล็อก เพราะ ledger ยังไม่เคยถูกใช้จริง |
| BUG42 (stock): การ์ด "เบิกใช้รอบนี้" คิดจากราคาเฉลี่ยวันนี้ ไม่ใช่ราคาที่ตีตราไว้ | ✅ Fixed (2026-08-13) → `renderStockSummary` คูณ `monthAgg.out × cost_per_unit` ปัจจุบัน ทั้งที่ `buildMonthlySeries` คำนวณ `outValue` ที่ตีตราไว้ให้แล้ว แต่ `deriveMonthAgg` ทิ้งไป เหลือแต่จำนวน. แก้: ส่ง `inValue`/`outValue` ผ่าน `monthAgg` แล้วใช้ค่านั้น. ตัวเลขเพี้ยน 104,653 vs 104,437 ในการทดสอบ |
| BUG43 (stock): `loadAllMovements` ไม่มี `.limit()` → PostgREST ตัดที่ 1,000 แถวเงียบ ๆ | ✅ Fixed (2026-08-13) → เรียง `created_at` ขึ้น + ไม่มี limit = พอ ledger โต 1,000 แถว **รายเดือนจะค้างอยู่ที่ข้อมูลเก่า ไม่อัปเดตอีกเลย** โดยไม่มี error. ยังไม่เกิดเพราะมี 15 แถว แต่ระเบิดเวลาแน่นอนเมื่อเริ่มใช้จริง. แก้: `.limit(20000)` + `console.warn` เมื่อชนเพดาน |
| BUG44 (stock, มือถือ): ปุ่ม "ยืนยัน" ของป๊อปอัพรับเข้า/เบิกออก **อยู่ใต้ขอบจอ** บนมือถือจอสั้น | ✅ Fixed (2026-08-13) → `.modal-sheet` สูงได้ถึง 90vh แล้วเลื่อนข้างใน — ฟอร์มรับเข้ามี 7 ช่อง (จำนวน/ราคา/ใบส่งของ/ผู้ขาย/รูป/หมายเหตุ) ยาวเกินจอ **iPhone SE (568px) และ iPhone 14 (664px) เปิดมาไม่เห็นปุ่มยืนยัน ต้องเลื่อนหาเอง** (Pixel 7 จอ 839px ไม่เจอ เลยรอบแรกไม่เห็น). แก้: `position: sticky; bottom: 0` ตรึงปุ่มไว้ท้ายกล่อง ช่องกรอกเลื่อนผ่านข้างหลัง + `box-shadow` ทาสีพื้นกันเนื้อหาโผล่ใต้ปุ่ม. **ทดสอบ 3 ขนาดจอจริง (320/390/412px) ผ่านหมด** |
| BUG45 (stock): **ยอดตั้งต้นถูกนับเป็น "ซื้อเข้า"** ในกราฟรายเดือน + รายงานกระทรวง | ✅ Fixed (2026-08-13) → `initial` ตกลงกระเป๋าเดียวกับ `in` → เดือนที่เปิดใช้ระบบจะรายงานว่า**ซื้อวัตถุดิบ 135,407 บาท ทั้งที่ไม่ได้ซื้ออะไรเลย** เป็นแค่ของที่มีอยู่ในโกดังอยู่แล้ว. รายงานกระทรวงก็เล่าเรื่องเดียวกัน (ยอดยกมา 0 · รับ 135,407) ซึ่งถ้าเทียบกับใบกำกับภาษีจะไม่ตรง. **เห็นจากการดูกราฟบนจอมือถือ** — แท่งเดือนแรกสูงลิ่วผิดสัดส่วน. แก้: แยก `initQty` ออกมาไม่นับทั้ง purchase และ consume → สมการ `ยอดยกมา = คงเหลือ − รับ + ใช้ − ปรับยอด` derive ยอดตั้งต้นเป็น **ยอดยกมา** ให้เอง ซึ่งตรงความจริง |
| BUG37 (PC): สร้าง PO ใหม่ไม่ได้ ถ้าวันเดียวกันมี PO ที่ archive ไปแล้ว — เลข auto ชนกับใบที่ archive แล้ววนเสนอเลขเดิมซ้ำ | ✅ Fixed (2026-08-10) → `nextPONumber()` + ตัวเช็คซ้ำก่อน INSERT อ่านจาก `db.pos` ซึ่งโหลดเฉพาะ `is_archived=false` → PO ที่ปิด+archive วันเดียวกันเป็นจุดบอด, DB มี `UNIQUE (po_number)` เลย reject ตลอด และ regen ก็เสนอเลขเดิมอีก = ทางตัน. แก้: ก่อน INSERT ยิง query `select po_number` ทั้งตาราง (รวม archive) แล้วส่งเข้า `nextPONumber(extraNumbers)` → เสนอเลขถัดไปที่ว่างจริง. **เจอจากการจำลองใช้งาน 2 ลูปเต็ม (สร้าง→ผลิต→QC→ส่ง→archive→สร้างใหม่) ไม่ใช่จากอ่านโค้ด** — ✅ แก้ฝั่งมือถือแล้ว (2026-08-10 รอบมือถือ) — ทั้ง `savePO` (ตอนบันทึก) และ `initAddPOTab` (ตอนเสนอเลข ผ่าน background refresh เดิมของ BUG29 เพื่อไม่ให้ฟอร์มค้างรอเน็ต) · desktop ก็เพิ่มให้เสนอเลขถูกตั้งแต่แรกเหมือนกัน |

## สิ่งที่ทำเสร็จแล้ว
- ✅ ระบบ Archive ปิดรอบรายเดือน (GAS + UI ครบ)
- ✅ Complete PO แสดง "✅ ส่งครบแล้ว" แทนเตือน overdue
- ✅ Archive parser ใช้ pattern-based (robust ทั้ง format เก่า/ใหม่)
- ✅ Dedup protection ใน archiveCompletedPOs()
- ✅ Bundle PO selector สำหรับทั้ง "เตรียมส่ง" และ "ส่งแล้ว"
- ✅ "กลับมาแก้ไข" เปลี่ยนเป็น toggle flag (ไม่ใช่สถานะ)
- ✅ ยุบช่องเพิ่มชิ้นงานเหลือ "เพิ่มหลายชิ้นพร้อมกัน" อันเดียว
- ✅ PWA ติดตั้งเป็นแอปบนมือถือได้
- ✅ ระบบ QC Inspection + defect tracking (defect reasons จาก config table)
- ✅ Defect reason management ในหน้าจัดการ (CRUD สาเหตุ defect)
- ✅ **Supabase migration เสร็จสมบูรณ์** — po-mobile.html ต่อ Supabase แทน GAS แล้ว
- ✅ **PIN login + User account** — login ด้วย PIN 4 หลัก, ดึง user จาก Supabase table `users`
- ✅ **Activity Log** — บันทึกทุก action (login, logout, add/edit/delete PO, archive, etc.)
- ✅ **Role & Permission system** — admin/supervisor/manager/staff + station-based access
- ✅ **User Management Panel** — หน้าจัดการผู้ใช้ (Admin only) ในหน้าจัดการ
  - CRUD ผู้ใช้: เพิ่ม/แก้ไข/ลบ user + validation (username/PIN ห้ามซ้ำ)
  - PIN toggle แสดง/ซ่อน (default ••••, กด 👁 เพื่อดู)
  - Station checkbox group (all/receiving/production/qc/shipping)
  - บันทึก activity_log ทุกการ add/edit/delete user
- ✅ **UI Refresh** — topbar gradient + pill-tab nav + เพิ่ม font-size ทั้งแอป
- ✅ **Archive: เอากลับ + ลบถาวร** (2026-03-25)
  - ปุ่ม ⋯ dropdown menu บน PO card ใน Archive detail (Admin only)
  - 🔄 เอากลับ → unarchive (is_archived=false) กลับหน้าหลัก
  - 🗑️ ลบถาวร → DELETE po_items + po_list จาก database
  - บันทึก activity_log ทุกครั้ง
  - ลบจนเดือนว่าง → กลับ archive home อัตโนมัติ
- ✅ **เลข PO format ใหม่** — default เปลี่ยนจาก `PO-67-xxx` เป็น `PO-YYMMDD-xx` (เช่น PO-260325-01)
  - แต่ละวันเริ่มนับ 01 ใหม่, auto-increment ตาม PO ที่มีอยู่ในวันนั้น
  - เป็นแค่ค่า default — user พิมพ์ทับได้ตลอดตามรูปแบบลูกค้า
- ✅ **Archive Export Excel** — ปุ่ม "📥 Export Excel" ในหน้า archive detail
  - เลือกเดือนใน archive → กดปุ่ม → ได้ไฟล์ `Archive-YYYY-MM.xlsx`
  - Sheet 1: สรุป PO (เลขที่, บริษัท, รุ่นรถ, วันรับ/ส่ง, สถานะ, จำนวนชิ้น)
  - Sheet 2: รายการชิ้นงานทั้งหมด (สถานะ, สี, วันส่ง, bundle PO)
  - Header สีม่วง (theme เข้ากับ Archive), แถวสลับสี, ชิ้นที่ส่งแล้วไฮไลท์เขียว
- ✅ **แก้บั๊กวันที่เลื่อน ±1 วัน** (2026-04-10)
  - สาเหตุ: ใช้ `toISOString()` ซึ่งคืน UTC — ไทย UTC+7 ทำให้ช่วง 00:00-06:59 วันที่ถอยหลัง 1 วัน
  - แก้: สร้าง `localISO(d)` ใช้ `getFullYear/getMonth/getDate` แทน ทั้ง 4 จุด
  - จุดที่แก้: `todayISO()`, `fixDateStr()` (2 จุด), Export filename
- ✅ **Mobile UI Redesign ตาม design handoff** (2026-04-20) — ดูรายละเอียดใน "Phase 2C" ด้านล่าง
- ✅ **Stabilization Pass — production bug sweep** (2026-04-20) — 7 bugs (BUG8-14) + 3 features จาก real-device testing
  - **QC flow rework**: Pass/Fail ไม่เขียน DB ทันทีแล้ว; stage decision → main save bar commits (path เดียวเหมือน status อื่น)
  - **Selection stability**: เปลี่ยน array-index → `_sbId` เป็น stable key, survives auto-refresh ทุก 30 วิ
  - **Mobile responsiveness**: event delegation + `touch-action: manipulation` แก้ ghost tap, 300ms delay
  - **State cleanup discipline**: `backToPoList` + `openPoItems` + `saveUpdate` ล้าง state ครบทุก path (qc-panel, qc-decision, save bar)
  - **QC-passed chip**: "ผ่าน QC · เตรียมส่ง" สีเขียวแทน "QC" สีม่วง เมื่อ qcPassed=true
  - **Archive "ปิด PO"**: แสดงวันที่ปิด = MAX(sent_date) ของ items ในแต่ละ PO card
  - **Archive delete month** (Admin only): ปุ่มลบทั้งเดือน + double confirm เพื่อเคลียร์ข้อมูลที่ export แล้ว
  - **Tab bar balanced per role**: ปุ่ม + (Add PO) centered เสมอ, tabs ที่ visible แบ่งซ้าย/ขวาเท่า ๆ กันผ่าน CSS `order`
- ✅ **PC Version — ลำดับ 1 complete** (2026-04-21 ถึง 2026-04-22) — ทำใน branch `Dev-PC` แล้ว merge main
  - **ไฟล์ใหม่**: `po-desktop.html` (~4100 บรรทัด, single-file เหมือน mobile), `index.html` viewport router (PC≥1024+mouse → desktop, อื่น ๆ → mobile), `.gitignore`
  - **8 screens ครบ**: Login (PIN pad + keyboard), Dashboard (KPI + Due soon + Urgent + Activity), PO List (filter + 9-col table), PO Detail (multi-select + bulk status update + **QC tri-state** Pass/Fail/Pending + reason display), Create PO (form + datalist autocomplete + auto PO number), QC Inspect (queue + inspect commit), Archive (expand + admin actions + Excel export), Manage (tabs + **User CRUD ครบ** modal + master data CRUD-lite)
  - **DB migration** `fix_po_items_status_check_allow_qc_prefix` (2026-04-21) — แก้ schema drift ที่ constraint ไม่มี 'QC/เตรียมส่ง' → mobile's QC Pass flow ที่เคย silent fail ตอนนี้ทำงานแล้วด้วย
  - **QC tri-state ใหม่** (ไม่อยู่ใน design handoff — extension): เพิ่ม "รอตรวจสอบ" button ข้าง Pass/Fail → ย้าย item ไปคิว QC โดยไม่ตัดสินเอง (match real factory workflow ที่แยกคนย้ายกับคนตรวจ)
  - **Isolation philosophy**: mobile + desktop share Supabase backend + identical data writes, แต่ code ไม่ share (copy logic แทน `<script src>` เพื่อให้แก้ mobile ไม่กระทบ desktop และกลับกัน)
  - **Bugs แก้ไขเพิ่ม (BUG15-18)**: missing DOM container, auto-refresh wipes state, CHECK constraint drift, silent save errors
- ✅ **Granular Permission Expansion — ลำดับ 1.5 complete** (2026-04-22) — แยก `manage` flag เป็น 4 sub-flags + เพิ่ม role ใหม่ `office`
  - **Role matrix (5 roles)**: admin (ครบ) · supervisor (ครบ ยกเว้น reassign role/station) · office (master data CRUD ครบ, ไม่เห็น Users tab) · manager (master data add/edit, ลบไม่ได้, ไม่เห็น Users tab) · staff (ไม่เข้า Manage)
  - **Permission flags ใหม่**: `manageUsers` (เห็น Users tab), `manageUserRoles` (เปลี่ยน role+station ของ user), `manageDataAdd` (เพิ่ม/แก้ master data), `manageDataDelete` (ลบ master data) — orthogonal จาก existing flags
  - **UI gating class ใหม่**: `.manage-users-only`, `.manage-data-add-only`, `.perm-delete-only`, `.role-admin-only` — ซ่อนปุ่มแทน disable เพื่อหลีก "click → permission denied" UX
  - **User modal**: role dropdown + station checkboxes จะ **disabled + opacity 0.55** + hint "(Admin เท่านั้นที่แก้ได้)" เมื่อ supervisor เข้ามาแก้ user
  - **Desktop Users sub-tab**: filter ออกจาก visible tabs ถ้า `!manageUsers`, auto-fallback ไป tab แรกที่เหลือ
  - **ไม่ต้อง migrate DB** — role field เป็น text, แค่เพิ่มค่า `'office'` ได้เลย
- ✅ **Mobile Update tab — filter chips** (2026-04-22) — เพิ่มแถว chips 5 อัน (กำลังทำ / 🔥 ด่วน / บางส่วน / เสร็จแล้ว / ทั้งหมด) ที่หน้า "👆 แตะ PO ที่ต้องการอัพเดท" parity กับ dashboard
  - Refactor `backToPoList` → แยก list render เป็น `renderUpdatePoList()` ที่ filter ตาม `updateListFilter` state + refresh chip counts
  - Scope dashboard's `setListFilter` ให้ query เฉพาะ `#dashboard-filter-chips` (เดิม query `.filter-chip` ทั้ง DOM = toggle ข้าม tab)
  - Auto-refresh 30 วิก็ re-render update tab ถ้าผู้ใช้นั่งอยู่ (counts live)
- ✅ **Desktop Archive — ปุ่ม "Archive ตอนนี้"** (2026-04-22) — เดิมไม่มี UI trigger, ต้องใช้ mobile. เพิ่ม action card + `archiveNow()` handler
  - Filter Complete POs จาก `db.pos` (in-memory fresh ผ่าน BUG20 fix) แล้วใช้ `_sbId` เป็น key สำหรับ UPDATE `is_archived=true`
  - Hide ปุ่มสำหรับ role ที่ `!hasPermission('archive')` (office, manager, staff)
  - Disabled state ถ้าไม่มี PO รอ archive
- ✅ **Mobile Android touch fix** (2026-04-22) — BUG22: แก้ status-opt ปุ่ม + searchable dropdown + saveUpdate error-reset บน Android Chrome (commit `7e9f97c` บน `Dev`)
  - Status picker: `ontouchstart="event.preventDefault();selectStatus(...)"` + CSS `touch-action: manipulation` → ตัด 300ms tap delay + กัน onclick-on-div ยิงไม่ตรง
  - Dropdown (Add PO): `mousedown` → `touchstart` (preventDefault กัน blur ปิด list) + `click` fallback สำหรับ desktop
  - `saveUpdate()`: เพิ่ม `return` ใน catch → error แล้วหยุด ไม่ล้างฟอร์ม (เดิม toast error แล้ว reset ฟอร์มต่อ user นึกว่า save สำเร็จ)
- ✅ **Admin-editable Permissions matrix** (2026-04-23) — toun ขอให้ admin แก้ permission ของ role ต่าง ๆ ผ่าน UI (ไม่ใช่แก้ code). commits `06842a6` (PC on Dev-PC) + `7205f87` (mobile on Dev). Cache v17
  - **DB**: new table `role_permissions` (PK `role+permission_key`, seed 50 rows = 5 roles × 10 flags). Applied via Supabase dashboard SQL editor (plugin auth ขาดการเชื่อมต่อตอนนั้น)
  - **PC**: sub-tab ที่ 6 ใน Manage ชื่อ "🔐 สิทธิ์ / Permissions" — filter ด้วย flag `roleAdmin: true` (ใหม่, เฉพาะ admin เห็น)
  - **Mobile**: pill switch ที่หัว `#tab-master` (admin-only ผ่าน `.role-admin-only`) → `[📦 Master Data]` / `[🔐 สิทธิ์ผู้ใช้]`. View toggle ผ่าน `switchManageView('data' | 'perms')`
  - **Toggle ทันที**: tap checkbox → UPSERT Supabase → mutate local `PERMISSIONS[role][key]` → `applyPermissions()` re-gate UI → activity_log + toast
  - **Admin row ล็อก**: UI disable + `savePermissionToggle` refuse `role='admin'` + `loadRolePermissions` ignore DB rows ที่ role='admin' → **defense in depth** กัน lock-out แม้ DB จะถูก hack
  - **Reset button**: re-upsert ครบ 50 rows ด้วยค่าจาก `PERMISSIONS_CODE_DEFAULTS_JSON` (snapshot ที่ freeze ตอน boot)
  - **Cross-device sync**: `loadRolePermissions` ยิงทั้งใน login (ก่อน `applyPermissions` / `showApp`) + auto-refresh 30s → sessions อื่น catch-up permission change ภายใน ≤ 30 วิ
- ✅ **Mobile Dashboard — Recent Activity section** (2026-04-23) — เพิ่ม "กิจกรรมล่าสุด" ท้าย dashboard (parity กับ desktop)
  - `loadRecentActivity()` fetch `activity_log` 10 rows ล่าสุด + `ACTION_LABELS` map action key → Thai label
  - `relTime()` + `escapeHtml()` helpers copy จาก desktop
  - `refreshActivitySection()` เรียกตอน login + auto-refresh 30s + หลัง save action
- ✅ **PO number format → `PO-DD/MM/YY-NN`** (2026-04-23, mobile + PC parity)
  - เปลี่ยนจาก `PO-YYMMDD-NN` (เลขติดกัน) → `PO-DD/MM/YY-NN` Buddhist year (พ.ศ.)
  - `(year + 543) % 100` ให้ 68 สำหรับ 2025 / 69 สำหรับ 2026 ตามธรรมเนียมไทย
  - `autoNextPO()` / `nextPONumber()` นับเลขจากทั้ง format เก่า + ใหม่ในวันนั้น → migration smooth ไม่มี collision
- ✅ **Edit-existing-PO flow + inline master-data add** (2026-04-23, mobile)
  - ทุก PO เปิดเข้าไปแก้ได้ผ่าน `editPO(sbId)`: pre-fill header fields + items ใน stacked form
  - **Edit shortcut button** ที่ subheader ของ Update tab มุมขวาบน (`.update-edit-btn`) — design ตรงกับ existing subheader icons
  - **Inline master-data add**: ถ้ากรอก company/car/part ใหม่ที่ยังไม่มีใน `config` table → ปุ่ม "➕ เพิ่ม X" ข้าง hidden dropdown → UPSERT + reload options ทันที (ไม่ต้องสลับไป tab Manage)
- ✅ **Per-item `car_model` migration** (2026-04-23, mobile + PC)
  - เดิม: `po_list.car_model` เป็น column เดี่ยวใน header → 1 PO = 1 รุ่นรถ. ขัดกับ real PO ที่ครอบคลุมหลายรุ่นในใบเดียว
  - ใหม่: `po_items.car_model TEXT` per-row (DB migration apply แล้ว manual ใน Supabase SQL Editor)
  - Mobile: `addItemRow` + `stackedItems[]` + `renderAddItemsList` รับ `carModel` per row. Legacy `po_list.car_model` ยังเก็บเป็น fallback (read path ดู items ก่อน)
  - PC: `renderCreateItemRow` → 6-col grid (`# | ชิ้นงาน | รุ่นรถ | สี | จำนวน | 🗑`). `refreshCreateSummaryModel()` derive dominant model สำหรับ summary
  - `getPoDisplayModel(po)` helper — prefer items' dominant model, fallback legacy header field — ใช้ข้าม due-soon/urgent/detail/QC cards
- ✅ **Stack duplicate items (มือถือ)** (2026-04-23) — Add PO form รวมชิ้นที่ part+model+color ซ้ำกันเป็น card เดียว + badge "× N ชิ้น" + expandable list
  - State source of truth: `stackedItems[]` (pure state → render pattern, ไม่ใช่ DOM mutation). Helpers: `addPiecesToStack` / `removeStack` / `removeStackPiece` / `toggleStackExpand`
  - Bulk-add grid: swap column order → **รุ่นรถ ซ้ายมือ** ก่อน part (toun's UX preference)
- ✅ **Update-tab item layout — inline model divider** (2026-04-23) — toun ย้ำ "ใช้ design เดิม" ทุก UI ใหม่
  - Target render: `คาดเอว │ Fortuner` (part name bold + 1px vertical divider + model, same row) + `554` (color code, next line)
  - CSS: `.item-model-inline` → `font-size: 12px; color: var(--ink-3); border-left: 1px solid var(--line); padding-left: 8px`
  - Tried horizontal divider → wrong. Tried "model below part" → wrong. Final: inline same-row with vertical `border-left` as the separator
  - **Outcome**: permanent feedback memory `feedback_design_consistency.md` — grep neighbor components before any UI write; never drift off token grid
- ✅ **BUG26 + BUG27** (2026-04-23, mobile) — ดู bug table ด้านบน
- ✅ **Supabase Realtime — ลำดับ 3 (Hardening) partial** (2026-04-24, mobile)
  - **Problem solved**: cross-device delay เดิม 30 วิ (polling) → Realtime WebSocket push <1 วินาที. ลูกน้องหลายจุด (รับ → ผลิต → QC → ส่ง) pipeline เดินเร็วขึ้น
  - **Flow**: boss ขอหาข้อมูลก่อน → ผมดึง Supabase docs (quotas, pricing, mobile gotchas) → boss decide Option B + full BUG28/29 ก่อน → ทดสอบ BUG28/29 ผ่าน → boss ขอต่อ Realtime → implement beta file ที่ `po-mobile-beta.html` → boss ทดสอบ cross-device ผ่าน → promote เป็น `po-mobile.html` + ลบ beta + bump v31
  - **Architecture** (invalidate-and-refetch pattern):
    - `sb.channel('po-tracker-changes').on('postgres_changes', {event:'*', schema:'public', table:X}, onRealtimeEvent).subscribe()` สำหรับ 5 tables: po_list, po_items, config, activity_log, role_permissions
    - `onRealtimeEvent` debounce 300ms แล้วเรียก `loadFromSupabase()` ทั้งชุด — ไม่ surgical update เพราะ error-prone (INSERT/UPDATE/DELETE × 6 tables × column mapping)
    - `isUserBusy()` guard (BUG28 pattern) ยัง gate re-render: event มา → update in-memory db ทุกครั้ง, render เฉพาะตอน user ไม่ busy
  - **Mobile stability**: `worker: true` ใน createClient config → ย้าย heartbeat ไป Web Worker กัน Android Chrome throttle ตัดสัญญาณตอน background. `heartbeatIntervalMs: 30000` + `visibilitychange` listener force-refresh ตอน phone unlock/tab visible + reconnect ถ้า channel state ไม่ 'joined'
  - **Defense in depth (3 layers)**: (1) Realtime WebSocket primary (<1s), (2) Polling 60s fallback ถ้า Realtime silent-dead (เดิม 30s ลดเหลือ 60s เพราะ Realtime handle fast path แล้ว), (3) polling tick skip ถ้า `_rtLastEventAt` อยู่ใน 45s ล่าสุด = ไม่ duplicate work เมื่อ Realtime healthy. (4) localStorage cache สุดท้ายถ้า offline
  - **Lifecycle**: `connectRealtime()` เรียกใน `showApp()` (ทั้ง login + session recovery). `disconnectRealtime()` ใน `doLogout()` cleanup channel + timers ครบ
  - **Reconnect policy**: CHANNEL_ERROR / TIMED_OUT / CLOSED → schedule reconnect 5s backoff, กัน reconnect loop ด้วย `_rtReconnectTimer` guard
  - **DB migration** (manual ใน Supabase dashboard SQL editor):
    - Enable RLS บนทุก table (po_list, po_items, config, users, activity_log, role_permissions) — Supabase Realtime requires RLS
    - `CREATE POLICY "allow_all" FOR ALL USING (true) WITH CHECK (true)` ทุก table — permissive = ไม่ lock ใครออก + match current anon-key behavior ทุกประการ
    - `ALTER PUBLICATION supabase_realtime ADD TABLE` 5 tables (ไม่ใส่ users — PIN login ใช้ localStorage cache ไม่ต้อง sync)
  - **Bandwidth impact**: egress ลดลง ~20 เท่า (polling 40KB × 3,000 ticks/วัน → Realtime 200 bytes × N events จริงเท่านั้น). Free tier 5 GB/เดือน ใช้เหลือ <5% แทน 60%
  - **Testing path**: beta URL (`po-mobile-beta.html`) serve ข้าง production (po-mobile.html) พร้อมกัน บน GitHub Pages เดียวกัน ลูกน้อง production ไม่ affect — boss ทดสอบ cross-device บน beta URL แยก
  - **Promotion**: copy beta file → po-mobile.html, delete beta file, bump cache v30→v31, merge 3 branches. Banner `#beta-banner` + APP_VERSION suffix `BETA` ตัดออก — production clean
- ✅ **Smart auto-refresh + Android tap fix (BUG28 + BUG29)** (2026-04-24, mobile)
  - **Problem**: ลูกน้องเปิดบนมือถือบ่น 2 อย่าง — จอ "เด้งไปมา" เป็นช่วง ๆ + ปุ่ม + Add PO กดไม่ค่อยติดบน Android
  - **Root cause 1 (bouncing)**: auto-refresh loop เดิมรัน `applyPermissions()` + `renderDashboard()` **ทุก 30 วิ ไม่ว่า user อยู่ tab ไหน** → innerHTML replace ใน #tab-dashboard + display toggle บน `.role-admin-only` etc. → layout shift. ถ้า user อยู่บน dashboard + scroll อยู่ → viewport เด้ง. Guard เดียวที่มี (`update-select-section display !== none`) ใช้กับ update tab เท่านั้น
  - **Root cause 2 (unresponsive +)**: `.tabnav button` CSS ไม่มี `touch-action: manipulation` → Android Chrome 300ms tap delay + feedback visual (transform:scale(.95)) สั้นแค่ .1s. `initAddPOTab` ยัง `await loadFromSupabase()` ก่อน reset form → ช่วง network (200-2000ms) form ยังโชว์ค่าเก่า → user tap + ซ้ำนึกว่าไม่ติด
  - **Fix (BUG28)**: `isUserBusy()` helper check 7 condition (selectedItems > 0 / `.sdropdown-list.open` / focused input / stackedItems > 0 / editPoId set / `has-save-bar` class / modal visible). setInterval tick skip **ทั้งหมด** ถ้า busy. `getActiveTabName()` gate: renderDashboard ทำเฉพาะตอน user อยู่ dashboard, renderUpdatePoList ทำเฉพาะ update + list view
  - **Fix (BUG29)**: CSS `.tabnav button` เพิ่ม `touch-action: manipulation` + `-webkit-tap-highlight-color: rgba(184,92,60,.18)` → ตัด 300ms delay + terracotta tint feedback. `initAddPOTab` refactor: synchronous reset จาก cached db ก่อน → render ทันที. Refresh เป็น IIFE background, auto-patch PO# เฉพาะถ้า still matches regex `/^PO-(?:\d{2}\/\d{2}\/\d{2}|\d{6})-\d+$/` (ไม่ override ถ้า user typed custom PO#)
  - **BUG23 collision safety intact**: savePO() line 5333-5348 ยังมี pre-INSERT `loadFromSupabase()` + auto-regen ถ้า db.pos มี duplicate → เสีย blocking await ที่ init time ไม่กระทบ correctness
  - **Option chosen** (boss decision 2026-04-24): **B + full** — ไม่เอา Realtime (ต้องหาข้อมูลเพิ่ม). Realtime ยังอยู่ใน roadmap ลำดับ 3
  - **Known followup** (not fixed in this commit): `po-desktop.html` line 2241 `setInterval(() => refreshData())` มี same pattern issue. Desktop ใช้ BUG16 guard (skip re-render ถ้ามี active edit state) แต่ไม่ใช่ full `isUserBusy` check — monitor ถ้า PC user บ่น จะ port มาที่หลัง

## 🗺️ แผนพัฒนา (Development Roadmap)

---

### ✅ Phase 2A — โหมดจุดงาน + Partial Update (เสร็จแล้ว)
- ✅ โหมดจุดงาน — role/station-based access control
- ✅ Partial Update — Supabase update ทีละ row (ไม่ overwrite ทั้ง sheet)

---

### ✅ Phase 2B — Migrate ไป Supabase (เสร็จแล้ว)
- ✅ สร้าง Supabase project + tables + ย้ายข้อมูล
- ✅ แก้ po-mobile.html ต่อ Supabase แทน GAS (supabase-js client)
- ✅ PIN login + User account + Activity Log
- ✅ Role & Permission system + User Management CRUD
- ✅ QC Inspection + Defect tracking
- ✅ Archive: เอากลับ + ลบถาวร

---

### ✅ Phase 2C — Mobile UI Redesign (เสร็จแล้ว 2026-04-20)
**สรุป**: ปรับหน้าตาทั้งแอปตาม design handoff `For mobile/PO tracker (1)/po_tracker_handoff/` — **~25 commits**
Design tokens จาก `tokens.css` (official) — Terracotta accent + warm cream palette

**L1 — Theme colors** (`3095d7f`)
- เปลี่ยน :root variables จาก blue → warm neutral + terracotta `#B85C3C`
- Status badges, topbar gradient, meta theme-color

**L2 — Component refinement** (`76dd4c3`, `2495731`)
- Cards: ลบ drop shadow → border 1px
- Form inputs: radius 10, border 1px, focus terracotta
- Buttons: hover brightness, outline variant
- Topbar: solid shadow → subtle border

**L3-A — Hero Stat Card** (`9840808`)
- Dark ink card บน Dashboard: 48px active PO number + 4-col split (ส่ง/ผลิต/QC/แก้ไข)

**L3-B — Urgent section + Due-soon** (`7b10509`, `4e25bca`)
- Urgent: flame icon + borderLeft danger, cap 5 POs, count chip
- Due-soon: horizontal scroll 2 cards, tone ตาม days-left

**Token migration + Login redesign** (`1de1467`, `0f186d6`)
- ใช้ tokens.css มาตรฐาน (--accent, --ink, --surface, etc.)
- Login: PO brand mark + PIN pad ใหม่ + cream bg

**POCard + SegmentedProgress + DueChip** (`bacb03d`)
- Mono PO number, 🔥 pulse animation, segmented bar ตาม status

**Screen-by-screen redesign** (`5741621`, `1a34ea5`, `9cd7cde`, `7acb3ec`, `b66d990`, `56bb491`, `13e9f01`)
- PO Detail modal (stats row + progress + grouped items)
- Update tab (selection banner, status picker, sticky save bar)
- QC dark hero + 2 decision cards
- Archive month cards + PO cards
- Manage tabs + User cards + tag chips
- Sync modal

**Minimalize** (`5e73cd7`, `fa24fc1`, `bb460f6`, `9e2a681`, `2ebc8fc`)
- ลบ Quick Actions (redundant กับ bottom tab)
- Emoji → SVG line icons (1.7 stroke)
- Update page: full detail layout (company/stats/progress/grouped)
- Status picker: icon + text (ไม่ใช่แค่สี)
- Status chip ต่อท้ายชื่อชิ้นงาน
- Typography hierarchy: PO number เด่นเป็น heading
- Fix save bar bug — body padding ขยายเมื่อ save bar ขึ้น

**Filter chips + Bottom tab bar** (`fc0a262`, `b8a599c`)
- Bottom tab bar fixed + center terracotta ➕ primary
- Filter chips แทน dropdown (กำลังทำ/ด่วน/บางส่วน/เสร็จ/ทั้งหมด)

---

### 🏭 Phase 2E — ERP + คลังสต๊อก (2026-07/08) ⭐ ล่าสุด

> 📖 **รายละเอียดฉบับเต็มอยู่ที่ `docs/ERP-STOCK.md` — session ใหม่อ่านไฟล์นั้นก่อน**

**สิ่งที่เกิดขึ้น:** toun ตัดสินใจขยายจาก PO Tracker → **ERP** โดย PO เป็น 1 หมวดในนั้น
สร้าง 2 ไฟล์ใหม่ (`erp.html`, `stock.html`) โดย**ไม่แตะไฟล์ PO เดิมเลยแม้แต่บรรทัดเดียว**
ขึ้น production แล้ว commit `4513a46`

| หัวข้อ | สรุป |
|---|---|
| **erp.html** | Dashboard กลาง — login PIN ชุดเดียวกับ PO, KPI จาก po_list, การ์ด 6 โมดูล, รองรับ PC (login แบบ 2 ฝั่ง + ตาราง 3 คอลัมน์) |
| **stock.html** | คลังสต๊อกเต็มรูปแบบ 3 แท็บ: คลังปัจจุบัน / รายเดือน / 🔐 สิทธิ์ |
| **ข้อมูลจริง** | วัตถุดิบ **15 รายการ**จากรายงานกระทรวง (iSingleForm) พ.ค. 2569 · มูลค่ารวม **135,406.80 บาท** |
| **ABC** | 5 รายการ = **75%** ของต้นทุนวัตถุดิบ (~157,600 บาท/เดือน) → กลุ่ม A บันทึกทุกครั้ง / กลุ่ม B-C นับเดือนละหน |
| **งานวิจัย** | ทำ deep research เรื่อง inventory best practice + ส่อง Odoo ก่อนออกแบบ (ผลอยู่ใน `docs/ERP-STOCK.md`) |

**ฟีเจอร์ stock.html:** movement ledger · ตาราง PC ตรงฟอร์มกระทรวง · เบิกผูก PO · ต้นทุนเฉลี่ยเคลื่อนที่ + ตีตราราคาทุกแถว · รายเดือนย้อนหลัง + แยกราคา/ปริมาณ · เอกสารรับเข้า (เลขใบส่งของ/ผู้ขาย/รูป) + จำกัดสิทธิ์ดู · ค้นหา+เรียง · เครื่องคิดเลขในช่องจำนวน (`3*5`) · ค่ากลาง→"ควรสั่ง N" · ยกเลิกรายการ · รายงานกระทรวง (คัดลอก/CSV) · Realtime + offline

**⏸️ ค้างอยู่ 2 เรื่อง:**
1. ~~**นับสต๊อก (stocktake)**~~ ✅ **เสร็จแล้ว 2026-09-09** — โหมด "📋 นับสต๊อก" + "🧹 ตั้งต้นใหม่" ในแท็บ 🔐 ผู้ดูแล (admin เท่านั้น) ดูวิธีใช้ที่หัวข้อ "ลำดับการเริ่มใช้สต๊อกจริง" ด้านล่าง
2. **Design ใหม่** — toun ส่งลิงก์ Claude Design มา (`ERP Home v2.dc.html`) แต่ **`DesignSync` ต้องการ `/design-login` ซึ่งใช้ได้เฉพาะเทอร์มินัลจริง session เว็บทำไม่ได้** → ต้องให้ toun กด **"Send to Claude Code Web"** หรือก๊อปไฟล์มาวาง

**✅ คำถามเรื่องสี — ตอบแล้ว (2026-08-13):** โรงงาน**ผสมสีเอง** คนงานผสมมือตามสูตรโปรแกรม Nippon Paint · มี**เครื่องวัดสี**แล้ว + ดูแผ่นพ่นด้วยสายตาควบคู่ · โปรแกรม **export ได้** · **เครื่องชั่งไม่ต่อคอม**
→ toun สั่ง**พักไว้** ทำเรื่องสต๊อกให้จบก่อน · บริบทครบทั้งหมดอยู่ที่ **`docs/BACKLOG-COLOR-MIXING.md`**

**⚠️ ผลตรวจสต๊อก (2026-08-13):** โมดูลเสร็จครบแต่**ยังไม่มีใครใช้เลย** — รายการเคลื่อนไหว 15 แถวเป็นยอดตั้งต้นล้วน (2026-07-25) รับเข้า/เบิกออก/ปรับยอด = 0 ทั้งหมด · สาเหตุหลัก: `stockIn/Out/Adjust/Reverse` เป็น true เฉพาะ admin ผู้ใช้อีก 9 คนกดบันทึกไม่ได้ · `qty_target` ว่าง 15/15 → ป้าย "ควรสั่ง N" ไม่เคยทำงาน · ต่ำกว่าขั้นต่ำแล้ว 3 รายการ (ทินเนอร์ 80/250 · ทรายขัดน้ำ 140/290 · สีโป๊วแดง 15/18) — รายละเอียดใน `docs/ERP-STOCK.md` §8

---

### 📋 ลำดับการเริ่มใช้สต๊อกจริง (toun ถาม 2026-09-25 — ยังไม่ได้ลงมือ)

**⚠️ กับดักที่ต้องกันไว้: "ตั้งต้นใหม่" ไม่ใช่ปุ่มล้างเป็นศูนย์แล้วค่อยกลับมากรอกทีหลัง** — หน้าจอนั้น**ขอยอดที่นับได้จริงตั้งแต่ตอนกด** toun เข้าใจตอนแรกว่าต้อง "ล้างก่อน → แล้วไปเดินนับ → แล้วเอามาใส่ช่องนับสต๊อก" ซึ่งจะได้รายการ "ปรับยอด" ที่ไม่จำเป็นตั้งแต่วันแรก. **ลำดับที่ถูกคือนับก่อน แล้วค่อยล้าง**

| ขั้น | ทำอะไร | หน้าไหน |
|---|---|---|
| 1 | เดินนับของจริงทั้งโกดัง จดใส่กระดาษ — **จดราคาต่อหน่วยล่าสุดจากใบส่งของมาด้วย** (ราคานี้คือจุดเริ่มของต้นทุนเฉลี่ย ถ้าใส่มั่วมูลค่าคลัง + รายงานกระทรวงเพี้ยนตามทั้งสาย) | กระดาษ |
| 2 | วัสดุที่ใช้จริงแต่ยังไม่มีในระบบ → กด **"เพิ่มวัสดุ"** ให้ครบก่อน เพื่อให้หน้าตั้งต้นลิสต์ครบในรอบเดียว | 📦 คลังปัจจุบัน |
| 3 | **🧹 ตั้งต้นใหม่** — กรอกยอดนับได้ + ราคา ทุกตัว · กด 🗑 ลบของทดลอง · พิมพ์ `ล้างข้อมูล` · กด · **เซฟไฟล์ Excel สำรองที่เด้งมา** | 🔐 ผู้ดูแล |
| 4 | ใช้งานปกติ — รับเข้า/เบิกออก ทุกวัน | 📦 คลังปัจจุบัน |
| 5 | **สิ้นเดือน** นับอีกรอบ → **📋 นับสต๊อก** ปรับให้ตรง (ประวัติเดิมอยู่ครบ) | 🔐 ผู้ดูแล |

**เทียบให้เห็นภาพ: ตั้งต้นใหม่ = ตั้งเลขศูนย์นาฬิกา (ทำครั้งเดียว) · นับสต๊อก = ตั้งเวลาให้ตรงทุกเดือน (ทำตลอดไป)** — ตอนเริ่มไม่ต้องใช้ "นับสต๊อก" เลย เพราะตั้งต้นใหม่รับตัวเลขที่นับได้ไปแล้วในตัว

**สถานะจริง ณ 2026-09-25 (ก่อนตั้งต้น):**
- วัสดุใช้งาน **16 รายการ** = ของจริงตามรายงานกระทรวง 15 + ของทดลองเหลือ **"สีขาว" ตัวเดียว** (toun ปิด `is_active` ของทดลองไปแล้ว 5 ตัว) → ตอนตั้งต้นกด 🗑 แค่ "สีขาว"
- ประวัติ **19 แถว** รอถูกล้าง (มีของทดลองปน เช่น เบิกสีพื้น 111 ลิตรที่ไม่เคยเกิด · รับเข้าที่เลขใบส่งของเป็น "2")
- มูลค่าที่ระบบบอกตอนนี้ **129,228.80 บาท** — ยังเชื่อไม่ได้จนกว่าจะตั้งต้น
- **`qty_target` ยังว่าง 13/16** → ป้าย "ควรสั่ง N" ยังไม่ทำงานเกือบทั้งคลัง · ต่ำกว่าขั้นต่ำ 3 รายการ
- **ยังไม่มีการใช้งานจริงเลย** — `stock_in`/`stock_out` ล่าสุดคือ 2026-08-25 (ที่เป็นการทดลอง) · ยังไม่เคยมี `stock_stocktake` หรือ `stock_baseline_reset`

---


---

### 🔨 กำลังทำอยู่ตอนนี้ (As of 2026-09-25)

**ไม่มีงาน code ค้าง** — งานที่ค้างอยู่เป็น**งานของ toun ในโรงงาน** ไม่ใช่งานเขียนโปรแกรม:

| ค้างอยู่ | ใคร | ทำไมสำคัญ |
|---|---|---|
| **เดินนับสต๊อกจริง แล้วกด "ตั้งต้นใหม่"** | toun | ตัวเลขในระบบยังเป็น mockup ทั้งหมด ใช้อ้างอิงอะไรไม่ได้จนกว่าจะทำ |
| ~~**ตั้งรหัส 6 หลักให้พนักงาน 5 คน**~~ | ✅ **toun ทำแล้ว 2026-09-25** | ตรวจฐานแล้ว 10/10 คนเป็น 6 หลัก ไม่มีรหัสซ้ำ |
| **ใส่ `qty_target`** | toun | ว่าง 13/16 → ป้าย "ควรสั่ง N" ไม่ทำงาน |
| **ให้พนักงาน (staff) เปิดหน้าสต๊อกได้** | ✅ **เสร็จ 2026-09-25** — ธงใหม่ `viewStock` · staff/manager เข้าตรงจากปุ่มในหน้า PO · ERP เหลือ admin/supervisor/office · ✅ ซ่อนตัวเลขเงินจาก staff/manager แล้ว (`viewStockDocs`) |

**ก่อนตอบคำถามเรื่อง "ระบบพัง/เข้าไม่ได้" ทุกครั้ง — เช็ค Supabase `status` ก่อน** หลับไปแล้ว 3 ครั้ง

### 🗄️ Deploy state (As of 2026-04-24 end of day)

**ไม่มีงาน active** — PC Realtime + isUserBusy + viewActivityLog parity เสร็จ (2026-04-24 late). ทุก feature ของ mobile วันนี้ port มา PC ครบแล้ว รอ toun สั่งงานต่อ

**Deploy state (ทุก branch ควรจะเท่ากัน หลัง commit + merge)**:
- ✅ PC Version (ลำดับ 1) + Granular Permissions + Office role (ลำดับ 1.5)
- ✅ BUG19–29 (constraint, po_status drift, archive, Android touch, cross-device PO#, dropdown scroll, save drift, edit-PO ReferenceError, form state leakage, **BUG28** auto-refresh bouncing, **BUG29** Add PO button unresponsive on Android)
- ✅ Admin-editable Permissions matrix (DB-backed, toggle, reset, admin locked)
- ✅ Mobile Dashboard — Recent Activity section
- ✅ **PO number format `PO-DD/MM/YY-NN` Buddhist year** — mobile + PC parity
- ✅ **Edit-existing-PO flow** + inline master-data add (mobile) + Edit shortcut button in Update-tab subheader
- ✅ **Per-item `car_model`** — migrated from PO header → per-row (mobile + PC)
- ✅ **Stacked duplicate items** (mobile Add-PO form) + bulk-add grid "รุ่นรถ ซ้ายมือ"
- ✅ **Update-tab item layout** — inline `คาดเอว │ Fortuner` + `554` (vertical divider via border-left)
- ✅ **Permanent design-consistency rule** in memory (`feedback_design_consistency.md`) — toun ย้ำ ไม่ต้องถามอีก
- ✅ **Smart auto-refresh (Option B)** — `isUserBusy()` guard + active-tab gate; ไม่เด้งใต้นิ้ว user + repaint เฉพาะ tab ที่เห็น (**both mobile + PC**)
- ✅ **Supabase Realtime** — WebSocket push <1s cross-device + `worker:true` background stability + polling 60s fallback + RLS permissive policies (**both mobile + PC**, channel names suffixed `-pc-` vs mobile to keep separate)
- ✅ **Recent Activity gated to admin + supervisor** (2026-04-24) — new `viewActivityLog` permission flag: admin + supervisor (หัวหน้า) = true; office/manager/staff = false. UI gate via `.view-activity-only` class + `applyPermissions()`. `refreshActivitySection()` also early-returns if no permission (saves Supabase round-trip). Admin-editable via Permissions sub-tab in Manage. Default seeded in `PERMISSIONS` matrix; DB seed SQL documented in session notes
- ✅ **PC Realtime + isUserBusy + viewActivityLog parity** (2026-04-24, **Dev-PC** branch) — port mobile features 1-3 to `po-desktop.html`:
  - **Realtime**: same `sb.channel('po-tracker-pc-changes').on('postgres_changes', {...})` subscription on 5 tables, `worker:true` client config, debounced 300ms refetch via `refreshData()`, reconnect with 5s backoff, visibilitychange listener. Channel name suffixed `-pc-` to keep PC + mobile channels separate (best practice — easier to debug per-client connection state in Supabase dashboard)
  - **isUserBusy()**: extracted from inline `hasActiveEdit` check in `refreshData()`. 5 conditions adapted for PC's state model: detail page selection/targetStatus, createState in progress, qcState selection, focused INPUT/TEXTAREA/SELECT, modal open. PC's modal selectors differ from mobile (`.modal-backdrop:not(.hidden)` instead of `#sync-modal display:flex`)
  - **Polling 30s → 60s + Realtime-recency skip**: same defense-in-depth pattern as mobile. Polling skips entirely if Realtime delivered an event within last 45s
  - **viewActivityLog + quickAddMaster**: PC's `PERMISSIONS` was missing BOTH flags (mobile had 12, PC had 10). Added both for full parity. Recent Activity column on Dashboard gated via inline `${hasPermission('viewActivityLog') ? '<column>' : ''}` (PC uses route registry render, no `applyPermissions` function). Added `.split-grid.single-col { grid-template-columns: 1fr }` so urgent column expands when activity hidden. `loadActivity(15)` skipped on login + on refresh if no permission (saves round-trip)
  - **No DB changes needed** — RLS + publication already set, role_permissions table already seeded with all 12 flags (mobile commit a63286e seeded `viewActivityLog` for all 5 roles; `quickAddMaster` was seeded earlier with the original Permissions matrix). PC's `loadRolePermissions` will now apply the rows that previously got silently ignored due to missing keys
  - **Cache** bumped v32 → v33 so PC users get the new code on next service-worker activation

**Next candidates** (ยังไม่เริ่ม toun ต้องสั่ง):
- ลำดับ 2 — Phase 3 ฟีเจอร์ธุรกิจ (6 features, ~2-4 สัปดาห์)
- ลำดับ 3 — Hardening + Backup (RLS, **Realtime**, auto-backup) — ควรทำก่อน user > 5 คน; toun ขอหาข้อมูล Realtime เพิ่มก่อน commit
- ลำดับ 5 — i18n Burmese (optional, parked)

### ⚠️ Incident log (เพื่อ learn from mistakes)

**2026-04-22 14:57 — BUG22 cross-session branch drift**
- toun เปิด Claude Code (claude.ai/code web) แก้ BUG22 (Android touch fixes — 3 bugs including silent data-loss in saveUpdate)
- Claude Code commit + push **ไปแค่ `Dev` branch** (สะกด branch flow แบบ mobile-only dev)
- main + Dev-PC ติดอยู่ที่ commit เก่ากว่า → production (GitHub Pages serve จาก main) **ไม่ได้รับ fix เลย** ประมาณ 2 ชม.
- VSCode session ที่เปิดอยู่คู่กัน detect ว่า remote Dev ขยับ → ตาม sync ครบ 3 branch + bump cache v11→v12 เพื่อให้ PWA installs pickup fix
- **Lesson**: Fix ของ mobile ต้อง merge ไป `main` ทันทีเพื่อ production → ตามด้วย `Dev-PC` เพื่อไม่ regression ใน active dev. ดูกฎใหม่ใน "⚠️ กฎสำคัญ" ส่วน Git Management

---

### 📋 ขั้นตอนที่เหลือ (เรียงตามลำดับ)

#### **✅ ลำดับ 1: PC Version** — **เสร็จ 2026-04-22** (ดูรายละเอียดใน Phase 2D หรือ "สิ่งที่ทำเสร็จแล้ว" ด้านบน)

#### **✅ ลำดับ 1.5: Granular Permission Expansion** — **เสร็จ 2026-04-22** (ดูรายละเอียดใน "สิ่งที่ทำเสร็จแล้ว" ด้านบน)
**สรุปผลลัพธ์**: 5 roles (admin / supervisor / **office** ใหม่ / manager / staff) + 4 permission flag ใหม่ (`manageUsers`, `manageUserRoles`, `manageDataAdd`, `manageDataDelete`) + UI-hide classes 4 ตัว

**ถ้าอนาคต toun ต้องการเพิ่มเติม** (เช่น per-user override, per-record restriction):
- เพิ่ม column `permissions JSONB` ใน `users` table → override default role permissions per user
- หรือใช้ Supabase RLS (Row Level Security) สำหรับ per-record filtering — แนะนำรวมกับลำดับ 3 Hardening

#### **⭐ ลำดับ 2: Phase 3 — ฟีเจอร์ธุรกิจ**
> ⚠️ รายการเดิมตรงนี้ stale (เขียนว่า "ระบบสต๊อก" ยังไม่ทำ ทั้งที่เสร็จแล้ว) และซ้ำกันสองรอบ — ลบทิ้ง
> **ดูงานที่เหลือจริง เรียงตามคุณค่า พร้อม dependency ที่ [`docs/STATUS.md`](docs/STATUS.md) §4**

#### **🛡️ ลำดับ 3: Hardening + Backup** (ควรทำก่อน user เยอะขึ้น)
- [ ] Supabase auto backup — ตั้ง scheduled backup รายวัน (Supabase Pro หรือ custom script)
- [ ] Row Level Security (RLS) — แต่ละ user เห็นเฉพาะข้อมูลที่ตัวเองเกี่ยวข้อง (ตอนนี้เป็น permissive `using(true)` ตาม PIN login — ดูเหตุผลใน decision log)
- [x] ~~Supabase Realtime~~ ✅ **เสร็จแล้ว** ทั้ง mobile + PC (2026-04-24)
- [ ] Error monitoring — log JS errors ขึ้น Supabase table หรือ Sentry free tier
- [ ] Rate limit — กัน abuse ผ่าน Edge Function middleware

#### **🚀 ลำดับ 4: Phase 4 — Scale Up** (เมื่อธุรกิจโตจริง)
- [ ] Mobile app จริง (React Native / Flutter) — ถ้ามีคนใช้ 100+
- [ ] Multi-tenant — รองรับหลายโรงงาน (ถ้า toun เปิดสาขา)
- [ ] Photo upload จริง — ใช้ Supabase Storage (รับของ + QC)
- [ ] Customer portal — ลูกค้า login มาดู status PO ของตัวเองได้

#### **🌏 ลำดับ 5: Optional — i18n TH/EN → MY/EN** (ยังไม่ตัดสินใจว่าทำ)
เพิ่ม toggle ภาษาให้ส่วนที่เป็นภาษาไทย → เปลี่ยนเป็นภาษาพม่าได้ (ส่วนที่เป็น English คงเดิม, user-entered data ไม่แปล)
- [ ] ระบบ i18n (แนะนำ: hybrid — `data-i18n` attribute สำหรับ static label + `t(key)` function สำหรับ template literal)
- [ ] Burmese font loading (Noto Sans Myanmar จาก Google Fonts สำหรับ iOS/old Windows)
- [ ] Language switcher UI (ตำแหน่งยังไม่ตกลง)
- [ ] Map display labels ของ item status จาก Thai ใน DB → Burmese ตอน render (ไม่แก้ schema)

**คำถามค้างที่ต้องถาม toun ก่อนเริ่ม** — อย่าเริ่ม code จนกว่าจะได้ทุกคำตอบ:
1. **ลูกน้องที่จะใช้ Burmese**: มีแล้วกี่คน? ใช้ role ไหน (staff/supervisor)?
2. **แหล่ง translation**: toun ให้รายการ TH→MY เอง (แม่นยำ 100%) หรือให้ฉันลองแปลก่อนแล้ว review?
3. **Scope เฟส 1**: เริ่มจาก Login + Dashboard + Update tab + PIN pad ก่อน (ส่วนที่ staff เห็นบ่อย) ค่อย expand — ok ไหม?
4. **Language switcher ตรงไหน**: (A) Topbar chip ข้างปุ่ม logout — แนะนำ; (B) หน้า login; (C) หน้า "จัดการ"; (D) auto ตาม `preferred_language` ใน `users` table (เพิ่ม column)?

**Decision log**: DB statuses (`'รับของแล้ว'`, `'กำลังผลิต'`, ...) เก็บเป็น Thai **data** — แปลง label ตอน render เท่านั้น. ไม่ migrate เป็น enum code เพราะจะกระทบทุก query ที่ `.eq('status', 'กำลังผลิต')` ใน codebase

---

### สรุปจำนวนขั้นตอนที่เหลือ
| ระดับ | จำนวนงาน | เวลาประเมิน | สถานะ |
|---|---|---|---|
| **1. PC Version** | 8 หน้าจอ + CRUD | 2-3 วัน | ✅ **เสร็จ 2026-04-22** |
| **1.5. Granular Permissions** | 1 feature พร้อม UI | 1-2 วัน | ✅ **เสร็จ 2026-04-22** |
| **2. Phase 3 ฟีเจอร์ธุรกิจ** | 6 ฟีเจอร์ | 2-4 สัปดาห์ | ⏳ pending |
| **3. Hardening + Backup** | 5 งาน | 3-5 วัน | ⚠️ ควรทำก่อน user > 5 คน |
| **4. Phase 4 Scale Up** | 4 งาน | ~1-2 เดือน | 🔮 เมื่อธุรกิจโตจริง |
| **5. Optional — i18n Burmese** | 4 งาน | 1-2 สัปดาห์ | 🌏 optional, parked |
| **รวมที่เหลือ (ไม่รวม optional)** | **~15 งาน** | **~1.5-2.5 เดือน** | |

## Architecture & Decision Log
- **ทำไมใช้ JSONP → fetch + credentials:omit**: Chrome ส่ง Google session cookie กับ JSONP → GAS redirect loop
- **ทำไมใช้ GitHub Pages + GAS**: toun ไม่มี server, ไม่มี budget — ใช้ฟรีทั้งหมด
- **ทำไมย้ายไป Supabase**: GAS ไม่รองรับ multi-user concurrent write, ไม่มี real database, query ช้า, ไม่มี realtime
- **Archive logic**: archive ตามเดือนที่ PO Complete, PO ที่คาบเกี่ยวเดือนให้ค้างไว้จนกว่าจะ Complete
- **SHA-256 password**: เดิมเป็น plain text → แก้เป็น hash แล้ว (จะเปลี่ยนเป็น PIN + Supabase auth ในอนาคต)
- **กลับมาแก้ไข = toggle flag**: ไม่ใช่สถานะแยก เพราะต้องดูได้ว่าของที่ตีกลับมาอยู่ขั้นตอนไหนแล้ว
- **Branch strategy**: main = production (save slot 1), dev = ทดลอง (save slot 2), merge เมื่อพร้อม
- **GAS deploy flow** (Legacy): แก้โค้ด → วาง code ทับใน Apps Script Editor → New Deployment → copy URL ใหม่ → อัพเดท HARDCODED_GAS_URL ใน po-mobile.html
- **Supabase migration strategy**: แก้ po-mobile.html ให้ต่อ Supabase แทน GAS → GAS ยังเก็บไว้เป็น backup → เมื่อ Supabase version stable แล้ว merge dev → main
- **ทำไมใช้ localISO() แทน toISOString()**: toISOString() คืน UTC ซึ่งไทย (UTC+7) ทำให้วันที่เลื่อน -1 วันช่วงเที่ยงคืน-ตี 7 — ใช้ getFullYear/getMonth/getDate ซึ่งเป็น local time ของ browser แทน
- **ทำไม selection ใช้ `_sbId` ไม่ใช่ array index**: `db.items` ถูก replace ทุก 30 วิจาก auto-refresh. ถ้ามีใคร add/delete item ระหว่างนั้น index เพี้ยน → toggleItem ชี้ผิด row → "เลือกชิ้นงานก่อน" toast ทั้งที่ user เลือกแล้ว. UUID ของ Supabase เป็น stable key
- **ทำไม QC Pass/Fail ไม่เขียน DB ทันที**: ให้ consistency กับ status อื่น (รับของ/ผลิต/ส่ง) ที่ตั้ง staged state แล้ว commit ผ่าน "บันทึก" bar. Pass/Fail เป็นแค่ decision stage + ตัวเลือก reason (ถ้า Fail); saveUpdate เป็น single commit path — ลด race condition + ง่ายต่อการ undo
- **ทำไม "ปิด PO" ใช้ MAX(sent_date) แทน column `archived_at`**: หลีกเลี่ยง schema change. Semantic ตรงกว่า — "ปิด PO" คือตอนของชิ้นสุดท้ายออก ไม่ใช่ตอน admin กดปุ่ม archive (อาจช้ากว่าเป็นสัปดาห์). Derived data > stored data ที่มีโอกาส de-sync
- **ทำไม tab bar ใช้ CSS `order` balance รอบ primary**: `display:none` ทำให้ flex sibling ขยายเติมที่ → primary + ถูก push ไปขวา. Alternative `visibility:hidden` ทำให้เหลือ slot ว่างทางขวา. การ compute `order` ใน JS ให้ non-primary tabs แบ่งซ้าย/ขวา รอบ primary = ไม่มี gap, ไม่ใช้ magic pixel, responsive
- **ทำไม PC/Mobile เป็น 2 ไฟล์ HTML แยก (ไม่ share script)**: mobile = locked stable, desktop = active dev. ถ้า share `shared.js` แล้วแก้ function สำหรับ desktop อาจ break mobile โดยไม่ได้ตั้งใจ. ยอมเสีย DRY (~100 บรรทัด duplicate) เพื่อ isolation. DB (Supabase) เดียวเป็น sync point, ไม่ต้อง share code
- **ทำไม QC tri-state (pass/fail/pending) ไม่ใช่ binary**: real factory workflow แยก 2 **บทบาท** — worker ย้ายของไปคิว (ไม่ต้องตรวจ) + QC inspector ตัดสิน (pass/fail). Binary บังคับ worker ตัดสินแทน inspector = ผิด domain model. Pending = `qc_passed IS NULL` ใน DB (nullable boolean รองรับอยู่แล้ว ไม่ต้อง migrate)
- **ทำไม viewport router ใช้ `wide && !isTouch`**: iPad (wide + touch) ควรได้ mobile UI (44px tap target) ไม่ใช่ desktop UI (32px click target). การใช้ touch detection ร่วมกับ width = ครอบคลุม iPad, 2-in-1 laptops ที่มี touchscreen. Override ผ่าน `?v=mobile` หรือ `?v=desktop` สำหรับ edge cases
- **ทำไม DB CHECK constraint ต้อง sync กับ code value**: เรื่อง `po_items_status_check` drift — constraint ของ DB กำหนดค่าที่อนุญาตไม่ตรงกับ code (DB มี 'เตรียมส่ง', code เขียน 'QC/เตรียมส่ง'). ทำให้ QC Pass silent fail. บทเรียน: ถ้า schema rule อยู่ทั้ง DB และ code ต้อง review กันเป็นคู่เสมอ ไม่งั้นจะ drift (เกิดซ้ำใน BUG19: `users_role_check` ไม่มี 'office' → ห้ามเพิ่ม enum-like value ใน code โดยไม่ migrate DB)
- **ทำไมใช้ permission flags orthogonal แทน role string check**: เดิมบางที่ hardcode `currentUser.role === 'admin'` ทำให้เพิ่ม role ใหม่ต้อง grep หาแก้ทุกที่. การ split เป็น flags (`manageUsers`, `manageDataDelete`, etc.) + attach ไปใน PERMISSIONS matrix = เพิ่ม role ใหม่ = เพิ่ม 1 row ใน matrix พอ. UI gating ใช้ class `.manage-users-only` (hide display:none) แทน `disabled` — เพราะปุ่มที่ disable ส่งข้อความผิดว่า "unlock ได้" กดลองแล้วเจอ error
- **ทำไม archive query ใช้ in-memory db.pos แทน DB query**: `SELECT WHERE po_status='Complete'` ขึ้นกับ column ที่อาจ drift stale (เรื่อง BUG20). ส่วน `db.pos[n].status` คำนวณสดจาก items ทุก load (ทั้ง mobile's syncPOStatuses และ desktop's computePoStatusFromItems). **Trust the derived value, use DB only for side effects** — filter in-memory แล้วส่ง ID list ไป UPDATE. บทเรียน: external queries (archive, dashboard) ควรอ่านจาก source of truth ล่าสุด ไม่ใช่ cached column
- **ทำไม filter chip queries ต้อง scope ด้วย `#container-id`**: mobile มี `.filter-chip` ใน 2 ที่ (Dashboard + Update tab). Query กว้าง `.filter-chip` toggle ทั้งสอง tab พร้อมกัน → UI race. Scope ด้วย `#dashboard-filter-chips .filter-chip` vs `#update-filter-chips .filter-chip` = state อิสระ. ใช้กับทุก class ที่อาจ repeat ใน multiple views ของ single-file HTML
- **ทำไม onclick บน `<div>` ต้องคู่กับ ontouchstart บน Android**: Android Chrome treats tap → touchstart → touchend → mousedown → mouseup → click (300ms delay + ghost risk). `onclick` บน `<div>` (ไม่ใช่ `<button>`) บางที synthetic click ไม่ยิงถ้าใน tap เคลื่อนนิดหน่อย. Pattern: `ontouchstart="event.preventDefault();handler(...)" onclick="handler(...)"` — touchstart ยิงบน mobile (preventDefault ตัด click ที่จะตามมา กัน double-fire), onclick fallback สำหรับ mouse/desktop. คู่กับ CSS `touch-action: manipulation` (disables double-tap zoom + 300ms delay). ใช้กับ status-opt และ sdropdown-item
- **ทำไม searchable dropdown ใช้ touchstart ไม่ใช่ mousedown**: เดิม `mousedown` กัน input's `blur` ยิงก่อน (desktop ok เพราะ mousedown ยิงก่อน blur). บน Android touch sequence = touchstart → touchend → mousedown → click, ระหว่างนั้น input อาจ blur ไปแล้ว → `list.classList.remove('open')` ใน blur handler ซ่อน list → mousedown ไม่ยิงบน item ที่ซ่อนแล้ว → hidden.value ไม่เซ็ต → form validation reject. แก้: `touchstart` (ยิงก่อนสุดในชีวิต touch) + `preventDefault()` (กัน synthetic blur+click) + `click` (fallback desktop)
- **ทำไม saveUpdate catch ต้อง return**: เดิม catch log + toast แล้วปล่อย control flow ลงต่อ → reset form + ปิด save bar + openPoItems(refresh). User เห็นสถานะกลับเป็น "ไม่ได้เลือกอะไร" นึกว่า save สำเร็จทั้งที่ Supabase throw. บทเรียน: error path ใน async flow ต้องมี explicit `return` (หรือ `throw` ต่อ) — อย่าปล่อย fallthrough เพราะ post-success cleanup จะหลอก user
- **ทำไม admin row ใน Permissions matrix ต้อง code-locked**: UI + save + load ทั้ง 3 ชั้นบังคับให้ admin = code defaults เสมอ. ถ้า admin ปิด `manage` ของตัวเอง (เช่น toggle ผิด) → admin เข้า tab Manage ไม่ได้ → แก้ permission ไม่ได้เลย dead-end ต้องงัด DB ซ่อม. Defense in depth: (1) UI `disabled` + 🔒 note, (2) `savePermissionToggle` refuse `role='admin'`, (3) `loadRolePermissions` ignore DB rows `role='admin'` — แม้มีคน INSERT ใน Supabase dashboard โดยตรง admin ก็ยัง lock อยู่. บทเรียนทั่วไป: **ถ้า decision ใน UI อาจ brick ตัวเอง ต้องกันที่หลายชั้น ไม่ใช่แค่ warning dialog**
- **ทำไมใช้ `JSON.stringify(PERMISSIONS)` snapshot ตอน boot แทน structuredClone ทุกครั้ง**: `const PERMISSIONS_CODE_DEFAULTS_JSON = JSON.stringify(PERMISSIONS)` ทำครั้งเดียวตอน script boot ก่อนมี chance mutate. String เป็น immutable by nature — snapshot ถูก freeze โดย JavaScript เอง ไม่ต้อง Object.freeze ที่อาจมี edge case. `JSON.parse(snapshot)` ได้ fresh object deep-copy ทุกครั้งที่ต้อง reset. Pattern นี้ = "functional immutability on mutable object" ด้วย zero-dependency
- **ทำไมเก็บ permissions ใน DB table แทน localStorage หรือ config blob**: (1) Cross-device sync — admin แก้ใน PC แล้ว mobile user คนอื่น pickup ได้ใน 30 วิ. localStorage = single-device only. (2) Per-cell atomic update — UPSERT 1 row ต่อ toggle แก้ concurrent edit ได้ดีกว่า single JSON blob ที่มี write-wins conflict. (3) Queryable — audit ได้ว่า `admin` ปิดสิทธิ์ `office.manageDataDelete` เมื่อไหร่ ผ่าน `updated_at` + `updated_by`. (4) Schema validates — `CHECK (role = ANY (...))` กัน typo. Trade-off: 1 round-trip ต่อ toggle แต่ toast ทันทีไม่ต้องรอ optimistic UI
- **ทำไม PO number format ใช้ `PO-DD/MM/YY-NN` Buddhist year แทน ISO `YYYY-MM-DD`**: toun + พนักงานอ่าน/เขียน PO number บนใบจริงด้วยมือเสมอ — Thai convention ใช้ พ.ศ. (68/69) กับ `DD/MM/YY` slash-separated. ISO `PO-20260423-01` ดู tech เกินไปสำหรับลูกน้องจุดรับของที่ copy ลงใบงาน. Buddhist year compute: `(year + 543) % 100`. Parser ของ `autoNextPO` / `nextPONumber` ต้องรับทั้ง format เก่า (`PO-YYMMDD-NN`) + ใหม่ (`PO-DD/MM/YY-NN`) ในวันเดียวกัน — migration smooth ไม่ break PO เดิม
- **ทำไม `car_model` ย้ายจาก PO header → per item**: real PO หลายใบ ครอบคลุมหลายรุ่นรถในใบเดียว (เช่น "คาดเอว Fortuner 10 ชิ้น + กันชนหน้า Vigo 5 ชิ้น"). เดิม 1 PO = 1 model ทำให้ user ต้อง split เป็น 2 PO เทียม. Migration: เพิ่ม `po_items.car_model TEXT` + keep `po_list.car_model` legacy fallback. Read path ใช้ `getPoDisplayModel(po)` — prefer items' dominant model (mode/most-frequent), fallback legacy header ถ้า items ไม่มี. Write path เลิกเขียน `po_list.car_model` สำหรับ PO ใหม่. Display tweak: "Fortuner + 2 อื่น" ใน card summary ถ้ามีหลาย model
- **ทำไม edit-existing-PO ไม่สร้างหน้าแยก แค่ reuse Add PO form**: Add PO form มีทุก field/widget ที่ edit ต้องการอยู่แล้ว (header + item list + inline master-data add). Spawning แค่หน้าเดียว + prefill state → ประหยัด ~200 บรรทัด เทียบกับสร้าง `#page-edit-po`. `editPO(sbId)` แค่ `initAddPOTab({ editingSbId: sbId, prefillFromDB })` แล้ว save path reuse เดิม. Trade-off: title bar ต้องเปลี่ยน "เพิ่ม PO" ↔ "แก้ไข PO-DD/MM/YY-NN" ตาม mode แต่ส่วนอื่นเหมือนกันหมด
- **ทำไม stacked items ใช้ state array แทน DOM mutation**: Add PO form เดิม spawn `<div class="item-row">` ตรง ๆ ตามที่ user กรอก. Stacking ซ้ำ part+model+color ผ่าน DOM mutation = ยุ่งมาก (ต้อง traverse, update badge, move delete buttons). `stackedItems[]` เป็น source of truth → helpers `addPiecesToStack` / `removeStack` mutate array → `renderAddItemsList` generates DOM. Pure state → render = test ง่าย, เพิ่ม feature expand/collapse เป็นแค่ flag ใน state. Pattern นี้เหมือน React controlled list แต่ด้วย vanilla JS — ideal เมื่อ form logic ซับซ้อน
- **ทำไม `.item-model-inline` ใช้ `border-left` แทน separator character `·` หรือ `/`**: toun reject "คาดเอว · Fortuner · 554" (metadata soup — อ่านยาก แยกไม่ออกว่าอะไรสำคัญ). คำขอ: vertical divider จริง ๆ ระหว่าง part กับ model, color code อยู่บรรทัดใหม่. Solution: CSS `border-left: 1px solid var(--line)` บน `<span>` ที่อยู่ inline-flex ถัดจาก part name — เส้นใช้ token `--line` (subtle gray), padding-left 8px จัด rhythm เหมือน `.po-card` dividers. ไม่ใช่ character เพราะ character ไม่ align กับ `line-height` ของ row + เปลี่ยน font size ก็เลื่อนตาม. Typography: 12px var(--ink-3) — ตรงกับ "secondary metadata" tier ใน feedback_design_consistency.md
- **ทำไม design consistency ต้องเป็น permanent memory rule ไม่ใช่ one-off correction**: ทุก ๆ new UI ที่ไม่ check neighbor component ก่อน → drift (hex literal แทน token, 13.5px ขนาดแปลก, metadata joined ด้วย · แทน vertical divider). toun เคย correction ครั้ง 2 ครั้ง 3 แล้ว message สุดท้าย (2026-04-23): "จำในระบบไว้นะว่า ให้ใช้รูปแบบ design เดิมตลอด...ไม่ต้องให้ฉันบอกอีก". บันทึก rule เป็น `feedback_design_consistency.md` ใน memory = ทุก session ในอนาคต Claude จะเห็น rule ตั้งแต่ boot (via MEMORY.md index). บทเรียนทั่วไป: **repeated feedback = implicit system rule that should be persisted, ไม่ใช่คำ nag ที่ Claude ลืมหลัง session**
- **ทำไม auto-refresh Option B (smart skip) ดีกว่า Option A (badge + manual tap) สำหรับธุรกิจ toun**: ลูกน้อง toun ทำงานหลายจุด (รับของ/ผลิต/ส่ง) ต้องเห็นข้อมูลอีกจุด live. Option A (badge) ต้องการ discipline ให้ลูกน้องกดเอง — ไม่สามเณรพูดยังไง ลูกน้อง factory ส่วนใหญ่จะลืมแตะ → data stale → ลูกน้อง A รับของ 5 ชิ้น / ลูกน้อง B ที่ผลิตไม่เห็น 30 วิ → business impact. Option B ทำงานเงียบเมื่อ user idle + skip เมื่อ user กำลังทำ action → ลูกน้องไม่ต้องเรียนรู้อะไรใหม่ + ข้อมูลสดเสมอ. Trade-off: code ซับซ้อนขึ้น ~30 บรรทัด (isUserBusy 7 conditions) — ยอมเพื่อ UX. Decision log: toun เลือก B + full โดยยัง defer Realtime (ขอหาข้อมูลเพิ่ม) — logical ดี เพราะ Realtime เปลี่ยน transport (polling → WebSocket) ไม่ใช่ policy. Policy (A vs B) เป็น prerequisite — ถ้ามี Realtime โดยไม่มี B → ยังเด้งอยู่ดี แค่ถี่ขึ้น
- **ทำไม `isUserBusy()` ใช้หลาย condition แทน single dirty-flag**: Flag เดียว (e.g., `isFormDirty`) ต้อง maintain ในทุก entry/exit path ของทุก form field — high risk ของ missed set/reset (เหมือน BUG11 save bar ค้าง). `isUserBusy` **อ่าน DOM state สด**ตอน tick → ไม่มี state ที่ต้อง sync. Condition list ออกแบบเป็น "ถ้าเห็น X user กำลังทำอะไรอยู่ไม่ควรขัด" — orthogonal, แต่ละข้อ independent. False positive (skip เกินจำเป็น) = ข้อมูล stale 30 วิเพิ่ม (ok). False negative (refresh ทั้งที่ user busy) = เด้ง (bad) → prefer false positive. Pattern: **derived state > stored flag** — copy decision ของ BUG20/21 ที่ query `db.pos.filter(p.status===Complete)` in-memory แทน cached column
- **ทำไม `getActiveTabName()` ใช้ DOM query แทน global state**: เดิม code dispatch tab via `switchTab(name)` แต่ไม่มี global `currentTabName`. Adding global = ต้อง sync ใน switchTab ทุก exit path + risk drift. `getActiveTabName()` อ่านจาก `.tabnav button.active` ที่ switchTab เขียนอยู่แล้ว (line 2966, 3592) = single source of truth ไม่มี duplicate state. Cost: O(5) DOM read per tick — negligible
- **ทำไม `initAddPOTab` refactor เป็น instant-reset + background-refresh safe**: สลับ order ทำได้เพราะ BUG23.2 safety net ยังอยู่ — `savePO()` (line 5333) มี pre-INSERT `loadFromSupabase()` + auto-regen PO# ถ้าซ้ำ → collision ตอน save ปลอดภัย 100%. Init-time refresh เป็นแค่ pre-fetch UX เพื่อ PO# แสดงถูกแต่แรก — ไม่ใช่ correctness invariant. Insight: **distinguish "nice-to-have fast path" vs "correctness invariant"** — ถ้าเผลอเอา invariant ไปเป็น async ไม่ block จะเกิด race; ถ้าเผลอเอา UX-hint ไป block จะเสีย UX. ดู safety net เดิมก่อนเสมอก่อนตัดสินใจ refactor
- **ทำไม regex `/^PO-(?:\d{2}\/\d{2}\/\d{2}|\d{6})-\d+$/` รองรับ 2 format**: BUG-free migration path — `PO-YYMMDD-NN` (เก่า) + `PO-DD/MM/YY-NN` (ใหม่ Buddhist year) ยังต้อง coexist ใน DB สำหรับ PO เก่าที่ค้างอยู่. regex match ทั้งสองเพื่อ detect "user ยังไม่ได้ customize PO#" → ถ้า match = auto-gen, background refresh แก้ได้. ถ้า user พิมพ์เลขรูปแบบลูกค้า (เช่น `CO-PO-12345`) → regex ไม่ match → ไม่แตะ. Defensive: better miss a possible auto-update than overwrite user intent
- **ทำไม Realtime ใช้ invalidate-and-refetch แทน surgical row-level mutations**: postgres_changes payload ส่ง row column names ของ Supabase (po_number, car_model, order_date, due_date) แต่ local db ใช้ field names ที่ map ไว้ใน `loadFromSupabase` (id, model, recv, due). Surgical update = ต้อง maintain duplicate mapping logic สำหรับ INSERT/UPDATE/DELETE × 6 tables × column list — error surface ใหญ่. Invalidate-and-refetch = event มา → debounce 300ms → reload ทั้งหมดครั้งเดียว → data consistency guarantee + code simple. Cost: 1 extra HTTP call ต่อ batch of events. สำหรับ scale ของ toun (17,000 writes/เดือน, debounced to ~2,000 refetches/เดือน) = ยัง <5% ของ 5 GB egress quota. **Rule**: complexity budget มีจำกัด — spend มันกับ reliability (reconnect, busy guard) ไม่ใช่ optimize ที่ไม่จำเป็น
- **ทำไม `worker: true` + `heartbeatIntervalMs: 30000` ต้องตั้งทั้งคู่สำหรับ mobile PWA**: Android Chrome throttle JavaScript timers ใน inactive tab → default heartbeat ที่รันจาก main thread อาจยิงไม่ทัน interval → Supabase server เห็นเงียบนานเกินไป → WebSocket ถูก disconnect silently. `worker: true` ย้าย heartbeat ไปรันใน Web Worker (separate thread, throttle ได้น้อยกว่า) + `heartbeatIntervalMs: 30000` = ชัดเจนให้ปลอดภัยจาก default อาจเปลี่ยน. References: [Supabase Troubleshooting — Silent Disconnections](https://supabase.com/docs/guides/troubleshooting/realtime-handling-silent-disconnections-in-backgrounded-applications-592794). **Rule**: ทุก Realtime feature บน mobile ต้องตั้ง 2 options นี้ — ไม่เป็น optional
- **ทำไมเก็บ polling 60s เป็น fallback แทน drop เลย**: Realtime WebSocket มี failure modes ที่ hard to diagnose จาก client (RLS policy misconfig, Supabase outage, network firewall block WebSocket). ถ้าขาด event silently → user เห็นข้อมูลค้างโดยไม่รู้ตัว. Polling fallback = ป้องกันโดย definition: ทุก 60s ยิง fetch ถ้าไม่ได้ event มาใน 45s → ถ้า Realtime ตาย user จะ sync กลับมาใน 60s (เหมือน pre-Realtime). Extra bandwidth = ~1-2% ของ Free tier (ไม่ significant). **Rule**: production feature สำคัญต้องมี fallback — Realtime เป็น optimization, ไม่ใช่ source of truth
- **ทำไม beta URL (beta file) คือ safer testing pattern กว่า feature flag**: feature flag = 1 file + runtime switch (`if (USE_REALTIME)`) — production จะใช้ code ชุดเดียวกับ beta → risk ของ beta code ไปโดน production user โดยไม่ตั้งใจ (misconfiguration, typo). Beta URL = 2 ไฟล์แยก → beta มี banner สีต่างชัดเจน + ลูกน้อง production ไม่เคย navigate ไป URL beta → 100% isolation. Trade-off: เก็บ 2 ไฟล์ copy กันชั่วคราว (~10K บรรทัด duplicate). หลังจาก promote → delete beta file = back to single source of truth. **Rule**: testing ของ production feature ที่กระทบ multiple devices ควร physical separation ไม่ใช่ logical branch ใน code เดียวกัน
- **ทำไม RLS policy ต้อง permissive `using (true)` ไม่ใช่ strict user-based policy**: toun's PIN login ไม่ใช่ Supabase Auth (ใช้ client-side localStorage + `users` table match). `auth.uid()` ใน RLS policy จะ return NULL เพราะไม่มี JWT token → strict policy `using (auth.uid() = user_id)` จะ block ทุกคน → app พัง. Permissive policy = match current behavior ของ anon key (เปิดให้ทุกอย่าง) — ไม่ downgrade security เพราะ baseline เดิมก็ permissive อยู่แล้ว. **ถ้าอนาคต toun ต้องการ proper per-user authorization** → ต้อง migrate ไป Supabase Auth ก่อน (Phase 4 scale-up) แล้วค่อยเขียน strict policies. **Rule**: RLS policy strictness ต้อง match authentication architecture — mismatch = lockout

- **ทำไม stock ใช้ต้นทุนเฉลี่ยเคลื่อนที่ ไม่ใช่ FIFO**: สี/ทินเนอร์เทรวมถังกัน แยกไม่ออกว่าลิตรไหนมาจากล็อตไหน — FIFO layers จึงไม่ตรงกับของจริงในโรงงานพ่นสี และซับซ้อนกว่ามากโดยไม่ได้ประโยชน์เพิ่ม. เฉลี่ยเคลื่อนที่: `(คงเหลือ×เฉลี่ยเดิม + จำนวนรับ×ราคาใหม่) ÷ รวม` คำนวณที่ server ตอนรับเข้า
- **ทำไมต้องตีตราราคาลงทุก movement (`unit_cost`)**: เดิมมูลค่าทุกรายงานคิดจาก `qty × stock_items.cost_per_unit` ซึ่งเป็น**ช่องเดียวที่แก้ได้** → พอซื้อของแพงขึ้นแล้วอัปเดตราคา **มูลค่าของเดือนที่ผ่านไปแล้วเปลี่ยนตามด้วย** ประวัติจึงเชื่อถือไม่ได้. พอตีตราแล้ว เดือนหนึ่ง = ผลรวมของแถวตัวเอง อ่านย้อนหลังแค่บวกเลข ไม่ต้องคำนวณใหม่ = **ถูกต้องขึ้นและเร็วขึ้นพร้อมกัน**. บทเรียนทั่วไป: ถ้าตัวเลขในอดีตเปลี่ยนได้เพราะแก้ค่าปัจจุบัน แปลว่าเก็บผิดที่
- **ทำไม stock ต้องเขียนผ่าน DB function ไม่ใช่ insert+update จาก client**: client อ่านยอดเข้าหน่วยความจำ คำนวณ แล้วเขียนทับ = **lost update** สองคนกดในวินาทีเดียวได้ผลลัพธ์เดียวกัน การเบิกครั้งหนึ่งหายเงียบ (BUG32). `apply_stock_movement()` ล็อกแถวด้วย `FOR UPDATE` → รายการที่เข้ามาพร้อมกันเข้าคิวแทนที่จะทับกัน. **โรงงานหลายจุดงานเจอแน่ ไม่ใช่แค่ความเสี่ยงทฤษฎี**
- **ทำไม `adjust` เก็บยอดสัมบูรณ์ แต่ `in`/`out` เก็บส่วนต่าง — และทำไมต้องอ่านจาก `balance_after`**: UI ของปรับยอดถามว่า "ยอดคงเหลือใหม่" เท่าไหร่ จึงเก็บค่าสัมบูรณ์เป็นธรรมชาติ แต่ทำให้ `qty` มีความหมายไม่เหมือนกันข้ามแถว. ถ้าเผลออ่านเป็นส่วนต่าง **การนับสต๊อกจะกลายเป็นการซื้อเข้า** (นับ 170→140 ขึ้น +1,400 แทน −300, BUG34). `balance_after` เป็นฟิลด์เดียวที่มีความหมายเหมือนกันทุกแถว → derive ส่วนต่างจาก chain นี้เสมอ
- **ทำไมยกเลิกรายการต้องออก counter-entry ไม่ใช่ลบแถว**: ledger ที่ลบได้ = ตรวจย้อนไม่ได้. `reverse_stock_movement()` ออกรายการกลับผูก `reverses_id` แถวเดิมยังอยู่ (ขีดฆ่า + ป้าย "ถูกยกเลิกแล้ว") → ประวัติแสดงทั้ง**ความผิดพลาดและการแก้ไข**. ข้อจำกัดที่ยอมรับ: ยกเลิกการรับเข้าคืนจำนวนได้ แต่ย้อนค่าเฉลี่ยไม่ได้ (ค่าเฉลี่ย un-blend จากแถวเดียวไม่ได้) — จะปรับตัวเองตอนรับเข้าครั้งถัดไป เหมือนระบบใหญ่ ๆ ทำกัน
- **ทำไมปรับยอดถูกรวมเข้า "ปริมาณที่ใช้" ในรายงานกระทรวง**: ฟอร์ม iSingleForm ไม่มีช่องปรับยอด แต่บังคับ `ยอดยกมา + รับ − ใช้ = คงเหลือ` ถ้าไม่รวมจะส่งไม่ผ่าน. ของที่นับขาด = ของหายไปจริง จึงรายงานเป็นการใช้ (ซึ่งตรงกับความจริงทางกายภาพ) แล้วเขียนกำกับในช่องหมายเหตุ. บทเรียน: เวลา export ไปฟอร์มภายนอก ต้องเคารพ**กติกาของฟอร์มนั้น** ไม่ใช่ยัดโครงสร้างภายในของเราลงไป
- **ทำไมไม่แนะนำเครื่องยิงบาร์โค้ดให้โรงงานนี้**: SKU แค่ 15 รายการ · ถังสีไม่มีบาร์โค้ดที่ใช้ได้ (ต้องพิมพ์สติกเกอร์แปะเอง = งานเพิ่ม) · สีเบิกแบบ "ตัก" ไม่ใช่ "หยิบชิ้น" → ยิงแล้ว**ยังต้องพิมพ์จำนวนอยู่ดี** บาร์โค้ดช่วยแค่ครึ่งเดียว. ทางที่ดีกว่าคือ **QR ติดที่ชั้นวาง** (ไม่ใช่ที่ถัง — ถังหมดแล้วทิ้ง QR หายไปด้วย) ส่องด้วยมือถือที่มีอยู่ ต้นทุน ~50 บาท. **หลักการ: ระบบสต๊อกไม่ล้มเพราะบันทึกช้า แต่ล้มเพราะคนไม่บันทึก** — ทุกการออกแบบต้องตอบว่า "ทำให้การบันทึกง่ายกว่าการไม่บันทึก" ยังไง
- **ทำไม OCR ควรเริ่มที่ใบส่งของ ไม่ใช่ลายมือช่าง**: เอกสารพิมพ์อ่านแม่นกว่าลายมือเปื้อนสีมาก และความเสี่ยงหลักของ OCR คือ **"ผิดแบบเงียบ"** — อ่าน `-13` เป็น `-18` ไม่มีอะไรดูผิดแต่สต๊อกเพี้ยนไป 6,500 บาท จึงต้องมีหน้าจอยืนยันทุกครั้ง ซึ่งกินเวลาไปส่วนหนึ่ง → **บันทึกทีละรายการ กดปุ่มเร็วกว่า OCR** OCR คุ้มเมื่ออ่านทีเดียวหลายแถว. เคล็ดลับที่เปลี่ยนเกม: **ออกแบบฟอร์มกระดาษเองแล้วพิมพ์แจก** (พิมพ์ชื่อวัสดุไว้ล่วงหน้า ช่างเขียนแค่ตัวเลขในช่อง) ความแม่นกระโดดขึ้นมาก
- **ทำไมรายการ "ยกเลิก" ต้องลงกระเป๋าของแถวต้นฉบับ ไม่ใช่กระเป๋าตรงข้าม**: ledger เขียนการยกเลิกเป็น movement ตรงข้าม (ยกเลิกการเบิก = แถว `in`) เพราะยอดคงเหลือต้องถูกต้อง — แต่**ความหมายทางบัญชีไม่ใช่การซื้อ** ถ้าแบ่งกระเป๋าตาม `movement_type` เดือนนั้นจะได้ทั้ง "ซื้อเพิ่ม" และ "ใช้เพิ่ม" ที่ไม่เคยเกิดขึ้น (BUG39 — เกินจริง 27% ในการทดสอบ). ตัวชี้ขาดคือ `reverses_id` → มองหาแถวต้นฉบับแล้วใช้ประเภทของมัน ส่วน delta ที่ derive จาก balance chain มีเครื่องหมายกลับด้านให้อยู่แล้ว **จึงกลายเป็นการลบออกโดยไม่ต้องเขียนเงื่อนไขเพิ่ม**. ผลข้างเคียงที่ถูกต้อง: ยกเลิกข้ามเดือน → เดือนที่ยกเลิกขึ้นยอดติดลบ (ไม่ไปแก้เดือนที่ปิดไปแล้ว) ซึ่งเป็นเคสที่ BUG35 เตรียม `signedIn/signedOut` ไว้รองรับพอดี. **บทเรียนทั่วไป: ถ้าแถวหนึ่งมีทั้ง "รูปแบบทางเทคนิค" และ "ความหมายทางธุรกิจ" อย่าจัดกลุ่มด้วยรูปแบบ**
- **ทำไมมูลค่าคงคลังปลายเดือนต้อง replay ค่าเฉลี่ยจาก ledger ไม่ใช่อ่าน `cost_per_unit`**: `cost_per_unit` คือค่า ณ วันนี้ ช่องเดียว แก้ทับตลอด — เอาไปคูณยอดของเดือน มิ.ย. เท่ากับพูดว่า "ของเมื่อ 2 เดือนก่อนราคาเท่ากับที่เพิ่งซื้อวันนี้" (BUG40). ที่เจ็บคือ**เคยแก้เรื่องนี้ไปแล้วครึ่งหนึ่ง** — ตอนที่ตีตรา `unit_cost` ลงทุกแถวเพื่อกันมูลค่าซื้อ/ใช้ย้อนหลังเปลี่ยน แต่ลืมยอดคงคลัง. ค่าเฉลี่ยย้อนหลัง derive ได้จาก `unit_cost` + `balance_after` ที่มีอยู่แล้ว โดยเล่นสูตรเดียวกับ `apply_stock_movement` ซ้ำ (`initial` ตั้งค่า · `in` ผสมใหม่ · `out`/`adjust`/แถวยกเลิก ไม่แตะ) **ไม่ต้องเพิ่มคอลัมน์**. บทเรียน: เวลาแก้ปัญหา "ประวัติเปลี่ยนได้" ต้องไล่ให้ครบทุกตัวเลขที่อ่านจากช่องปัจจุบัน ไม่ใช่แค่ตัวที่เพิ่งเจอ — `grep cost_per_unit` ทุกจุดที่คูณกับยอดของอดีต
- **ทำไมเลือกบล็อกยอดติดลบที่ server แทนเตือนแล้วให้ผ่าน**: `confirm()` เดิมกดผ่านได้ในวินาทีเดียว และผลที่ตามมามองไม่เห็นจากหน้าจอ — มูลค่าคงคลังติดลบ · **ค่าเฉลี่ยราคาถูกล้างทิ้งตอนรับเข้าครั้งถัดไป** (ผสมด้วย `GREATEST(qty,0)` = 0) · ฟอร์มกระทรวงมียอดติดลบจนส่งไม่ได้. ยอดติดลบไม่เคยเป็นความจริงทางกายภาพ มันคือความผิดพลาดทางบัญชีเสมอ — และทางออกที่ถูกต้องทั้งสองทาง (บันทึกรับเข้าที่ตกหล่น / ปรับยอดให้ตรง) อยู่ห่างแค่ปุ่มเดียว **การปฏิเสธจึงผลักให้ ledger เข้าใกล้ความจริง ไม่ใช่ผลักคนออกจากระบบ**. ข้อความ error พก**ยอดที่มีจริง**ติดไปด้วย เพื่อให้จอที่ค้าง (คนอื่นเบิกตัดหน้า) ยังบอกตัวเลขที่ใช้ได้. ตัดสินใจบล็อกได้เต็มที่เพราะ ledger ยังไม่เคยถูกใช้จริง — ถ้ามีข้อมูลจริงแล้วต้องคิดหนักกว่านี้
- **ทำไม `#toast` ต้องมี `pointer-events: none` เสมอ**: `toast()` เขียนข้อความลง div แล้วถอด `.show` ออกอย่างเดียว — **ข้อความยังอยู่ ความกว้างยังอยู่** div จึงลอยค้างที่ `z-index:9999` กลางจอตลอดอายุหน้า ทั้งที่ `opacity:0`. บน PC พลาดไปโดนน้อยเพราะเมาส์เล็ง แต่บนมือถือ `bottom:40px` กลางจอ = ตำแหน่งปุ่มยืนยันท้าย modal พอดี (BUG38). **จับได้เพราะทดสอบด้วย viewport มือถือจริง** — Playwright ฟ้องตรง ๆ ว่า element ไหนกินคลิก ซึ่งอ่านโค้ดเปล่า ๆ ไม่มีทางเห็น. กฎ: element ตกแต่งที่ลอยทับ (toast / overlay / badge / ribbon) ต้อง `pointer-events: none` โดยดีฟอลต์ แล้วค่อยเปิดเฉพาะลูกที่ต้องกดได้
- **ทำไม query ที่ feed การคำนวณต้องใส่ `.limit()` ชัด ๆ**: PostgREST ตัดผลลัพธ์ที่ 1,000 แถวเงียบ ๆ ไม่มี error. `loadAllMovements` เรียง `created_at` **ขึ้น** → พอ ledger โตเกิน 1,000 จะเก็บของเก่าไว้แล้วทิ้งของใหม่ = **รายงานรายเดือนค้างอยู่ในอดีตถาวรโดยไม่มีสัญญาณอะไรเลย** (BUG43). ใส่ limit ที่ตั้งใจ + warn เมื่อชนเพดาน = ความผิดพลาดกลายเป็นเสียงดัง. บทเรียน: ทุก query ที่ผลลัพธ์ถูกเอาไป**รวมยอด** ต้องรู้ว่าเพดานอยู่ตรงไหนและจะรู้ตัวได้ยังไงเมื่อชน
- **ทำไมทดสอบ RPC กับฐานข้อมูลจริง แทนที่จะเชื่อ shim**: เลขคณิตของสต๊อกทั้งหมดอยู่ใน plpgsql ฝั่ง server — `shim` ที่ผมเขียนเองจะสะท้อนแค่ *ความเข้าใจของผม* ไม่ใช่ของจริง. วิธีที่ใช้: อ่าน `pg_get_functiondef()` ออกมาก่อน → ยิง RPC จริงบน**วัสดุทดสอบชั่วคราว** (สร้าง → ทดสอบครบลูป → ลบทิ้ง ตรวจว่ากลับมา 15/15/135,406.80 เป๊ะ) → แล้วค่อยถอดสูตรนั้นลง shim เพื่อทดสอบ UI. เจอ 2 อย่างที่ shim ไม่มีวันบอก: **overload ซ้อน 2 ตัวของ `apply_stock_movement`** (เสี่ยง PGRST203) และพฤติกรรมยอดติดลบของจริง
- **~~ทำไม PIN 4 หลักที่ผิด ต้องรอ 1.5 วิก่อนแจ้งว่าผิด~~ (เลิกใช้แล้ว 2026-09-09 — ดูข้อ "6 หลักเท่านั้น" ท้ายรายการ)**: ระหว่างเปลี่ยนผ่าน admin ใช้ 6 หลัก คนอื่นยัง 4 หลัก แป้นจึงต้องลองที่ 4 ก่อน **แล้วห้ามฟ้องทันที** เพราะหลักที่ 5 อาจกำลังจะมา. แต่ถ้าเงียบไปเลย คนที่รหัส 4 หลักผิดจริงจะเห็นว่า**ไม่มีอะไรเกิดขึ้น** แล้วตัวเลขที่ค้างอยู่จะไปปนกับที่พิมพ์ครั้งถัดไปจนเพี้ยน — **เจอจากการทดสอบ ไม่ใช่จากอ่านโค้ด**. ทางออก: พลาดที่ 4 → ตั้งเวลา 1.5 วิ ถ้ามีหลักที่ 5 มาก็ยกเลิกเวลา ถ้าไม่มีก็ฟ้องว่าผิดแล้วล้างให้
- **~~ทำไมห้ามตั้ง PIN ที่เป็นคำนำหน้าของคนอื่น~~ (เลิกใช้แล้ว 2026-09-09 — ดูข้อ "6 หลักเท่านั้น" ท้ายรายการ)**: พอมีทั้ง 4 และ 6 หลักในระบบเดียวกัน แป้นจะลองที่หลักที่ 4 เสมอ → ถ้าใครถือ `1112` ขณะที่ admin ถือ `111222` **การพิมพ์รหัส admin จะล็อกอินเป็นคนนั้นตั้งแต่หลักที่ 4** โดยไม่มีใครรู้ตัว. `savePin` จึงปฏิเสธรหัสที่ขึ้นต้นเหมือนกันทั้งสองทิศ ไม่ใช่แค่รหัสซ้ำตรง ๆ — **นี่คือสิ่งที่ทำให้ระบบผสม 4/6 หลักปลอดภัยพอจะใช้ได้จริง**
- **ทำไม session ใช้ `sessionStorage` แล้วต่อกันได้ข้ามหน้า**: ทั้ง 4 ไฟล์อยู่ origin เดียวกัน `sessionStorage` แชร์กันภายในแท็บเดียว → ล็อกอินที่ ERP แล้วกดไป PO ในแท็บเดิม = ไม่ต้องใส่ซ้ำ. ที่ผ่านมา PC ถามซ้ำเพราะ **`po-desktop.html` เป็นไฟล์เดียวใน 4 ไฟล์ที่ `setItem` แต่ไม่เคย `getItem` กลับ** — เขียนแล้วไม่เคยอ่าน. เพิ่ม session recovery ให้เหมือนอีก 3 ไฟล์ก็จบ ไม่ต้องเปลี่ยนกลไกอะไรเลย และ timeout 30 นาทีเดิมยังเป็นตัวตัดเหมือนเดิม
- **ทำไม `CREATE OR REPLACE` ใช้ไม่ได้เมื่อเพิ่มพารามิเตอร์ให้ DB function**: Postgres ผูก identity ของฟังก์ชันไว้กับ **signature (ชนิดพารามิเตอร์ครบชุด)** ไม่ใช่ชื่อ → เติมพารามิเตอร์ตัวที่ 11 แล้วสั่ง REPLACE = ได้ฟังก์ชัน**ตัวที่สอง** ไม่ใช่การแทนที่. ถ้าตัวใหม่มี default ทั้งสองตัวจะรับ call เดิมได้เท่ากัน PostgREST เลือกไม่ถูก ตอบ PGRST203 → **ทุกการเรียกล้มหมด ไม่ใช่แค่ของใหม่** (BUG46 ทำให้บันทึกสต๊อกไม่ได้ทั้งระบบ). สิ่งที่ต้องทำคือ `DROP FUNCTION <ลายเซ็นเก่า>` เสมอ แล้วตรวจด้วย `pg_proc` ว่าเหลือแถวเดียว. **บทเรียนที่ลึกกว่านั้น: ผมเขียนคำเตือนเรื่อง PGRST203 ไว้ในคอมเมนต์ migration เมื่อวาน แล้ววันรุ่งขึ้นก็เดินเข้ากับดักเดิม — คอมเมนต์เตือนคนอ่าน แต่ไม่มีอะไรเตือนคนเขียน ต้องมีขั้นตอน "ตรวจ pg_proc หลัง migrate" อยู่ในลิสต์ ไม่ใช่อยู่ในความจำ**
- **ทำไม shim ทดสอบ UI จับบั๊กประเภทนี้ไม่ได้เลย**: shim resolve `sb.rpc('ชื่อ')` ด้วยชื่ออย่างเดียว ส่วน overload resolution เกิดที่ PostgREST/Postgres เท่านั้น → เทสต์ 43/43 ผ่านหมดทั้งที่ production เรียกไม่ได้สักครั้ง. **ชั้นที่ shim จำลองไม่ได้ ต้องตรวจกับฐานข้อมูลจริง** — เหมือนที่เคยสรุปไว้ตอนทดสอบ RPC ว่า shim สะท้อนแค่ความเข้าใจของผม ไม่ใช่ของจริง
- **ทำไมใช้ .xlsx จริง ไม่ใช่ CSV ทั้งที่ CSV ง่ายกว่ามาก**: คนที่จะกรอกคือ**พนักงานสต๊อกที่ใช้โปรแกรมไม่เป็น** — Excel บนเครื่องภาษาไทยเซฟ CSV เป็น codepage ท้องถิ่นโดยดีฟอลต์ **ภาษาไทยกลายเป็นขยะทันทีที่เซฟ** และยังขึ้นกล่อง "จะเก็บรูปแบบนี้ไหม" ที่ทำให้คนไม่กล้ากดต่อ · .xlsx ไม่มีคำถามเรื่อง encoding เลย และเก็บวันที่เป็นวันที่จริงไม่ใช่ข้อความที่ Excel จัดรูปแบบใหม่เอง. ค่าที่จ่ายคือไลบรารี 900KB — แก้ด้วยการ**โหลดตอนกดปุ่มเท่านั้น** คนที่แค่มาเบิกทินเนอร์ไม่ต้องโหลด
- **ทำไมต้องมีหน้า "ตรวจก่อนนำเข้า" ไม่ import ทันที**: ไฟล์ 40 แถวที่พังแถวที่ 23 แล้ว import ไปครึ่งหนึ่ง = สต๊อกอยู่ในสภาพที่ไม่มีใครรู้ว่าจริงหรือไม่จริง และแก้ยากกว่าตอนยังไม่เริ่ม. ตรวจทั้งไฟล์ก่อน → บอกทีละแถวว่าผิดตรงไหน (ไม่มีวัสดุชื่อนี้ / ประเภทผิด / วันที่อนาคต) → คนแก้ในไฟล์แล้วส่งใหม่. **บรรทัดที่เขียนไว้ชัดว่า "ยังไม่มีอะไรถูกบันทึกจนกว่าจะกดปุ่ม" สำคัญพอ ๆ กับตัวตรวจ** เพราะคนที่ไม่มั่นใจจะไม่กล้าลอง
- **ทำไม import ต้องเรียงเก่าไปใหม่ก่อนส่ง**: แต่ละแถวถูกตรวจยอดคงเหลือตอนที่ server ประมวลผล ถ้าส่งสลับลำดับ การเบิกอาจถูกปฏิเสธเพราะของยังไม่ถูกรับเข้าในรอบเดียวกัน. เรียงตามวัน-เวลาก่อน = แถวหลังยืนบนยอดที่แถวก่อนทิ้งไว้ ตรงกับลำดับที่เกิดขึ้นจริง
- **ทำไม backdating ต้องขยับ `balance_after` ของแถวที่อยู่หลังด้วย**: ยอดคงเหลือเป็นค่าสะสม และ**ทั้งรายวันและรายเดือน derive จากผลต่างของ `balance_after` ที่ติดกัน** แทรกแถวกลางโดยไม่ขยับแถวหลัง = chain ขาด รายงานเพี้ยนทั้งหมดโดยไม่มี error. `apply_stock_movement` จึงคำนวณยอดของแถวย้อนหลังจากแถวที่อยู่ก่อนหน้า**ในเชิงเวลา** แล้ว `UPDATE ... SET balance_after = balance_after + delta` ทุกแถวที่อยู่หลัง — ทดสอบกับฐานข้อมูลจริงแล้วได้ chain เดียวกับกรอกตามลำดับเป๊ะ. **สิ่งที่ยอมแลก**: ค่าเฉลี่ยราคายังผสมที่ยอดวันนี้ ไม่ได้ replay จากจุดแทรก (un-blend จากแถวเดียวทำไม่ได้ — `reverse_stock_movement` ก็ยอมแลกแบบเดียวกัน) ส่วนจำนวนและราคาที่ตีตราไว้รายแถว ซึ่งเป็นสิ่งที่รายงานอ่านจริง ยังตรงเป๊ะ
- **ทำไมกัน `RETRO_WOULD_GO_NEGATIVE` แยกจาก `INSUFFICIENT_STOCK`**: แถวย้อนหลังอาจ "ของพอ ณ วันนั้น" แต่ทำให้**วันถัดมาติดลบ** (ทดสอบ: เบิก 90 วันที่ 2 ตอนมี 100 → ถูกปฏิเสธ เพราะวันที่ 5 จะเหลือ −20) ถ้าเช็คแค่แถวตัวเองจะปล่อยผ่านแล้วพัง chain ทั้งเส้น
- **ทำไมแท็บ "รายวัน" ต้อง derive จาก `allMovements` ที่โหลดอยู่แล้ว ไม่ query ใหม่**: ledger ทั้งก้อนถูกดึงมาให้รายเดือนใช้อยู่แล้ว (`loadAllMovements`) การกรองตามช่วงวันเป็นแค่การ filter ในหน่วยความจำ → **สลับแท็บไม่มีค่าใช้จ่าย ไม่มีสถานะโหลด** และที่สำคัญกว่า: **ตัวเลขทุกแท็บมาจากแหล่งเดียวกัน** ถ้าแยก query จะมีโอกาสที่รายวันกับรายเดือนไม่ตรงกันเพราะดึงคนละเวลา. ค่าที่จ่ายคือต้อง `select` คอลัมน์เพิ่ม (`created_by,doc_no,supplier,note`) ซึ่งถูกกว่าการยิง query ที่สองมาก
- **ทำไมรายวันต้องคิด delta จาก balance chain ซ้ำอีกครั้ง แทนที่จะอ่าน `qty`**: เหตุผลเดียวกับ BUG34 — `adjust` เก็บยอดสัมบูรณ์ และแถวยกเลิกเป็น movement ตรงข้าม ถ้าอ่าน `qty` ตรง ๆ การนับสต๊อกจะโผล่มาเป็น "รับเข้า 140" ในบันทึกรายวัน. ใช้ `bucketTypeOf`-แบบเดียวกับรายเดือน (`dailyKindOf`) เพื่อให้ **ตัวเลขบนหน้ารายวันกับหน้ารายเดือนเล่าเรื่องเดียวกันเสมอ**
- **ทำไมสรุปรายวัน/รายช่วงรวมเป็น "บาท" ไม่รวมเป็น "จำนวน"**: 15 รายการมีหน่วยต่างกัน (กก./ลิตร/แผ่น) บวกกันแล้วไม่มีความหมาย — ตัวเลขเดียวที่บวกข้ามวัสดุได้คือมูลค่า. ส่วนจำนวนแสดงเป็น "กี่รายการ" ซึ่งบวกได้จริง
- **ทำไมประวัติต้องแบ่งหน้า ไม่ใช่แค่ขยาย limit**: `.limit(20)` เดิมทำให้ **รายการที่เก่ากว่านั้นกดยกเลิกไม่ได้ตลอดกาล** (ปุ่มยกเลิกอยู่บนแถว) การขยายเป็น 100 ก็แค่เลื่อนปัญหา. `.range(from, from+20)` ดึงเกินมา 1 แถวเพื่อ**ถามว่ายังมีต่อไหม** โดยไม่ต้อง `count` แยก — เห็นปุ่ม "ดูเพิ่ม" ก็แปลว่ายังมีจริง ๆ ไม่ใช่เดา
- **ทำไมเปลี่ยนจาก "3 วันก่อน" เป็นวันที่จริงในประวัติ**: relative time อ่านง่ายตอนดูว่า "เพิ่งเกิดอะไร" แต่งานจริงของหน้านี้คือ**สืบว่าวันที่ 5 เกิดอะไร** ซึ่ง relative ตอบไม่ได้เลย เก็บ relative ไว้เฉพาะภายใน 1 ชม. ที่มันชนะจริง
- **ทำไมทางกลับ ERP ต้องกั้น 2 ชั้น ไม่ใช่แค่ซ่อนปุ่ม**: toun ขอปุ่มกลับจาก PO → ERP แต่กำชับว่า "เฉพาะคนที่มีสิทธิ์". ตรวจแล้วพบว่า **`erp.html` กับ `stock.html` เดิมไม่มีการกั้นเลย** — ใครมี PIN ก็เข้าได้ ที่ผ่านมารอดเพราะ**ไม่มีใครรู้ URL** ซึ่งไม่ใช่การป้องกัน (bookmark / ประวัติเบราว์เซอร์ / ส่งลิงก์ต่อ ก็เข้าได้หมด) ถ้าใส่ปุ่มเฉย ๆ จะยิ่งกระจาย URL ออกไป. จึงทำพร้อมกัน: **ซ่อนปุ่ม** (`.view-erp-only` / `data-perm="viewERP"`) + **ปฏิเสธที่หน้าปลายทาง** (`enforceERPAccess()` ใน `showApp()` ครอบทั้งทางล็อกอินใหม่และทาง session recovery). **หลักการ: การซ่อนทางเข้าไม่เท่ากับการล็อกประตู — ต้องมีตัวตรวจอยู่ที่ประตูเสมอ**
- **ทำไมหน้าปฏิเสธต้องมีทางออก 2 ทาง**: ถ้าเด้งไปหน้า login เปล่า ๆ คนงานจะกดวนไม่รู้จบเพราะ PIN ถูกแต่เข้าไม่ได้ — ดูเหมือนระบบพัง. หน้าปฏิเสธจึงบอกเหตุผลตรง ๆ + ปุ่ม **"ไปหน้า PO Tracker"** (ที่ที่เขาควรอยู่ ผ่าน `./` เพื่อให้ router เลือก build ตามเครื่อง) + **"ออกจากระบบ"** (เผื่อยืมเครื่องกันใช้) และเขียน `erp_access_denied` ลง activity_log ให้ toun เห็นว่าลิงก์รั่วไปถึงใคร
- **ทำไมแยก `viewStock` ออกจาก `viewERP`** (toun สั่ง 2026-09-25 — **แทนที่ข้อถัดไป**): toun ต้องการให้หน้า ERP เป็นของ**ระดับหัวหน้า** (admin/supervisor/office) ส่วนพนักงานหน้างานบันทึกสต๊อกได้โดย**ไม่ต้องเห็น ERP**. ธงเดียวทำสองอย่างนี้พร้อมกันไม่ได้ — ที่ผ่านมา staff ได้ `stockIn/stockOut` แล้วแต่หน้าสต๊อกปฏิเสธเพราะเช็ค `viewERP` **สิทธิ์ที่เปิดให้จึงใช้ไม่ได้จริงเลย** (เจอจากการทดสอบล็อกอินเป็น staff). ตอนนี้: `stock.html` เช็ค `viewStock` (`enforceStockAccess`) · `viewERP` ใช้ตัดสินแค่**ทางกลับ** (← ไป ERP หรือ PO) และหัวเล็ก ("ERP · คลังสต๊อก" / "PO Tracker · คลังสต๊อก") · หน้า PO โชว์ปุ่มสต๊อกเฉพาะ `viewStock && !viewERP` — ฝั่งออฟฟิศเข้าผ่าน ERP อยู่แล้ว **ได้ปุ่มเดียว ไม่ใช่สอง**. manager ถูกย้ายไปฝั่ง "เข้าตรง" ด้วย เพราะ toun ระบุชื่อแค่ 3 role — เปิดกลับได้ด้วยสวิตช์เดียวในแท็บ 🔐 ผู้ดูแล (เพิ่ม 2 แถว "เข้าคลังสต๊อก"/"เข้าหน้า ERP" ไว้ที่นั่นแล้ว). **ไม่ต้อง migrate schema** — `role_permissions` ไม่มี CHECK บน `permission_key`
- **ทำไมตัวเลขเงินใช้สวิตช์ `viewStockDocs` ตัวเดียว ไม่แยกธงใหม่** (toun สั่ง "ซ่อนตัวเลขจากพนักงาน" 2026-09-25): ธงนี้ซ่อนราคาซื้อ/ผู้ขาย/เลขใบส่งของอยู่แล้วในรายวัน·Excel·CSV·พิมพ์ แต่**มูลค่าคลัง · คอลัมน์ราคา/มูลค่า · ยอดรวมหมวด · แท็บรายเดือน · ราคาเฉลี่ยตอนรับเข้า** ยังโชว์ให้ทุกคน = ซ่อนครึ่งเดียว. ถ้าแยกเป็นสองธง จะมีสถานะแปลก ๆ อย่าง "เห็นมูลค่าคลังแต่ไม่เห็นราคา" ที่ไม่มีใครต้องการ → รวมเป็นสวิตช์เดียว `canSeeMoney()` **เห็นเงินหรือเห็นแค่จำนวน ไม่มีครึ่ง ๆ**. ค่าจริงในฐานตรงกับที่ toun ต้องการอยู่แล้ว (เปิด: admin/supervisor/office · ปิด: manager/staff) **ไม่ต้องแก้ DB**. ช่องราคาตอนรับเข้า**ไม่ซ่อน**แต่เริ่มว่าง (เดิมเติมราคาเฉลี่ยให้ = เผยตัวเลข) และตัดข้อความเทียบกับค่าเฉลี่ยทิ้ง — เว้นว่างแล้ว server ใช้ `COALESCE(p_unit_cost, avg)` ค่าเฉลี่ยไม่เพี้ยน. PC ตารางซ่อน 2 คอลัมน์ผ่าน `body.no-money .col-money` เพราะ `<th>` เป็น HTML คงที่. ทดสอบ 4 role × มือถือ/PC สแกนหา "บาท" หรือเลขมีคอมม่าทุกหน้า 72/72
- **ทำไมรวมเฉดด้วย `report_group` แบบข้อความ ไม่ใช่ parent_id** (toun ขอ 2026-09-25 — "สีจริงมีหลายเฉด 801, 802 แต่ส่งสำนักงานใส่แค่สีจริง"): แต่ละเฉดต้องเป็นแถวของตัวเอง เพราะ**ยอดและต้นทุนเฉลี่ยต่างกันจริง** (801 ราคาไม่เท่า 802) และการเบิกต้องรู้ว่าหยิบเฉดไหน — รวมเป็นแถวเดียวไม่ได้. ส่วน**การรวม**เป็นเรื่องของการแสดงผลกับรายงานล้วน ๆ จึงไม่แตะ ledger เลย (`apply_stock_movement` ไม่รู้จักกลุ่ม). เลือก**ข้อความ + กุญแจ = report_group หรือชื่อตัวเอง** แทน FK เพราะ: (1) วัสดุ "สีจริง" เดิม 18 ลิตรที่มี ledger แล้ว**กลายเป็นหัวกลุ่มได้ทันที ไม่ต้องย้ายข้อมูล** (2) ถ้าปิดตัวเดิมทิ้งตอนตั้งต้นใหม่ กลุ่มยังอยู่ ไม่ต้องมี "แถวหัวกลุ่มปลอม" ที่ไม่มีของจริง (3) ถ้าใช้ parent_id หัวกลุ่มจะเป็นทั้ง "วัสดุ" และ "หมวด" ในแถวเดียว ต้องตัดสินว่ายอดของมันนับหรือไม่นับ. ค่าที่จ่าย: เปลี่ยนชื่อหัวกลุ่มต้องไล่อัปเดตเฉดตาม (`saveStock` ทำให้แล้ว) · **กติกาที่บังคับ**: หน่วยทุกเฉดต้องตรงกัน (บวกลิตรกับถังไม่ได้ และฟอร์มกระทรวงรับหน่วยเดียว) — ถ้าข้อมูลเก่าหน่วยไม่ตรง หัวกลุ่มโชว์ "หน่วยไม่ตรงกัน" แทนการบวกผิด ๆ · เข้ากลุ่ม = รับหมวด + `ministry_seq` ของกลุ่มอัตโนมัติ. **ยอดรวมบนหัวกลุ่มนับทุกเฉดเสมอ** แม้ค้นหาจนเหลือเฉดเดียว (บอก "แสดง 1 จาก 3") เพราะคำถามของหัวกลุ่มคือ "สีจริงมีทั้งหมดเท่าไหร่" · รายงานกระทรวง: รวมจำนวนทุกช่อง ราคา = ยอดเงินซื้อรวม ÷ จำนวนซื้อรวม (เฉลี่ยถ่วงน้ำหนัก) · **กับดักที่เจอตอนทำ**: `renderStockTable` มีตัวแปร local ชื่อ `groupTotals` อยู่แล้ว ฟังก์ชันใหม่ชื่อเดียวกันถูกบังจนตาราง PC ไม่มีแถวรวม — ตั้งชื่อใหม่เป็น `groupSum` · ทดสอบ 27/27
- **ทำไมหน่วยวัสดุเป็นรายการที่ต้องเพิ่มผ่านปุ่ม ไม่ใช่ช่องพิมพ์อิสระ** (toun สั่ง 2026-09-26): ช่องพิมพ์อิสระทำให้หน่วยเดียวกันมีหลายตัวสะกด ("กก." / "กิโลกรัม" / "โล") ซึ่งตอนนี้**มีผลจริงแล้ว** — กลุ่มรวมยอด (`report_group`) บังคับหน่วยตรงกันเป๊ะ และรายงานกระทรวงรับหน่วยเดียวต่อบรรทัด. เก็บใน `config` type `stock_unit` (ที่เดียวกับ master list อื่น — ไม่สร้างตารางใหม่) **ต้องขยาย CHECK `config_config_type_check` ก่อน** ไม่งั้น insert ล้มเงียบ (ซ้ำรอย BUG17/19/31 เป็นรอบที่ 4 ถ้าลืม). ปุ่ม "＋ เพิ่มหน่วย" คุมด้วยธงใหม่ `stockAddUnit` (admin/supervisor/office เปิด · manager/staff ปิด · สลับได้ในแท็บ 🔐 ผู้ดูแล) กั้น 2 ชั้น: ซ่อนปุ่ม + `addStockUnit()` ปฏิเสธเองถ้าไม่มีสิทธิ์. คนที่เพิ่มวัสดุได้แต่ไม่มีธงนี้ (manager) **ยังเลือกจากรายการได้** แค่เพิ่มหน่วยใหม่ไม่ได้. รายการที่โชว์ = config + หน่วยที่วัสดุใช้อยู่จริง → หน่วยเก่าที่ไม่อยู่ในรายการยังเลือกกลับได้ตอนแก้ไข ไม่ถูกเปลี่ยนเป็นตัวแรกเงียบ ๆ · พิมพ์ซ้ำ (ต่างแค่ตัวพิมพ์/ช่องว่าง) = เลือกตัวเดิมให้ ไม่เพิ่มซ้ำ · ~~ยังไม่มีปุ่มลบหน่วย~~ (มีแล้ว — ดูข้อถัดไป) — หน้า PO อ่าน config แบบกรองตาม type อยู่แล้ว แถว `stock_unit` ไม่รั่วไปที่นั่น · ทดสอบ 21/21
- **ทำไมลบหน่วยต้อง "ย้ายวัสดุไปหน่วยอื่น" ก่อนเสมอ และลบแบบ hard delete** (toun สั่ง 2026-09-26 — "ก่อนลบให้เตือน บอกว่าวัสดุไหนใช้หน่วยนั้น แล้วจะเปลี่ยนเป็นหน่วยไหนแทน"): หน่วยที่หายไปจากรายการแต่ยังติดอยู่บนวัสดุ = ข้อมูลที่เลือกกลับไม่ได้และรวมกลุ่มไม่ได้ จึง**ไม่มีทางลบโดยทิ้งวัสดุไว้กับหน่วยเดิม**. ใช้ธง `stockAddUnit` ตัวเดิม (ป้ายเปลี่ยนเป็น "เพิ่ม/ลบหน่วย") — คนที่ดูแลรายการคือคนเดียวกัน ไม่แยกธงให้สับสน · กั้น 2 ชั้นเหมือนปุ่มเพิ่ม. **ขั้นตอน**: แผงเตือน query `stock_items` **สดจาก DB ทุกสถานะ** (ไม่ใช่ `stockItems` ที่มีแค่ตัวที่เปิดใช้ — ตัวที่ปิดไปแล้วจะค้างหน่วยที่ไม่มีอยู่) → แสดงชื่อ + ยอด "80 กิโลกรัม → 80 กก." + นับตัวที่ปิดใช้งาน + **บอกตรง ๆ ว่าตัวเลขไม่ถูกแปลง** (ลิตร→ถัง ต้องปรับยอดเอง) + เตือนถ้าการย้ายทำให้กลุ่มรวมยอดหน่วยไม่ตรงกัน → บังคับเลือกหน่วยแทนถ้ามีคนใช้ → `confirm()` → **UPDATE วัสดุก่อน แล้วค่อย DELETE แถว config** (ถ้า update พัง ไม่มีอะไรหาย · ถ้า delete พังหลัง update ก็แค่มีหน่วยว่าง ๆ ค้างในรายการ). UPDATE ใช้ `.eq('unit', X)` ณ ตอนกด ไม่ใช่รายชื่อที่โชว์ → วัสดุที่เพิ่งเพิ่มระหว่างเปิดแผงก็ถูกย้ายด้วย · ถ้าแผงบอก "ไม่มีใครใช้" แต่ตอนกดมีคนเพิ่งใช้ → หยุด แจ้ง แล้วตรวจใหม่. **hard delete ไม่ใช่ `is_active=false`** เพราะไม่มีอะไรอ้างถึงแถว config (วัสดุเก็บหน่วยเป็นข้อความ) และถ้าปิดแบบ soft แล้วมาเพิ่มชื่อเดิมอีกจะได้แถวซ้ำ · ห้ามลบหน่วยสุดท้าย (ไม่งั้น `loadStockUnits` ตกไปใช้ FALLBACK) · ไม่ต้อง migrate — RLS `config`/`stock_items` เปิด delete/update อยู่แล้ว · log `stock_unit_delete` {unit, replaced_with, items} · ทดสอบ 31/31 + ชุดเดิม 157/157
- **ทำไมปุ่มลบวัสดุใช้ธงใหม่ `stockDeleteItem` แทน `manageDataDelete` และลบแบบซ่อน** (toun สั่ง 2026-09-28 — "หาปุ่มลบไม่เจอ · เปิดสิทธิ์ให้เฉพาะแอดมิน"): ปุ่มลบเดิมมีอยู่แล้วแต่ซ่อนอยู่ท้ายฟอร์มแก้ไข (กดวัสดุ → แก้ไข → เลื่อนลงสุด) และคุมด้วย `manageDataDelete` ซึ่ง**เปิดให้ supervisor/office อยู่แล้ว** (ใช้ลบ master data ของหน้า PO) — ถ้าแค่ย้ายปุ่มออกมาให้เห็น หัวหน้าก็จะลบวัสดุได้ด้วย ขัดกับที่ toun สั่ง. แยกธงใหม่ admin เท่านั้นแทนการ hardcode `role==='admin'` (ตามกฎ) และ toun เปิดให้ role อื่นได้เองในแท็บ 🔐 ผู้ดูแล · DB ใส่แถว false ให้ 4 role ไว้ชัด ๆ. ปุ่มโผล่ 3 จุด: 🗑 บนการ์ด (มือถือ) · "ลบ" ท้ายแถว (PC) · "ลบวัสดุนี้" ในหน้ารายละเอียด + ปุ่มเดิมในฟอร์มแก้ไขเปลี่ยนมาใช้ธงเดียวกัน · `deleteStock()` ปฏิเสธเองถ้าไม่มีสิทธิ์ (กั้น 2 ชั้น). **ยังเป็น soft delete (`is_active=false`)** — ledger อ้าง `item_id` ลบจริงไม่ได้อยู่แล้ว และลบผิดกู้คืนได้ด้วยการเปิด `is_active` กลับ. กล่องยืนยันนับประวัติสดจาก DB (`count: 'exact', head: true`) แล้วบอก: ของที่ยังเหลือ+มูลค่า (เฉพาะคนเห็นเงิน) · ประวัติยังอยู่ · **รายงานกระทรวงย้อนหลังจะไม่แสดงวัสดุนี้** (เพราะ `buildMinistryRows` วนจาก `stockItems` ที่มีแค่ตัวที่ใช้งาน — **ข้อจำกัดที่รู้แล้ว ยังไม่แก้** เพราะถ้าแก้ตอนนี้ ของทดลอง 5 ตัวที่ปิดไปจะโผล่กลับในรายงาน · ควรแก้หลังตั้งต้นใหม่ ดู `task.md` B5) · ถ้าวัสดุเป็นชื่อหัวกลุ่ม บอกว่าเฉดยังรวมยอดกันต่อ. ใช้ `confirm()` (ไม่ใช่พิมพ์คำแบบตั้งต้นใหม่) เพราะย้อนกลับได้ · ทดสอบ 32/32 + ชุดเดิม 188/188
- **ทำไม "รวมยอดกับ" กลายเป็น "หมวดย่อย" ที่เป็นแค่หัว ไม่ใช่วัสดุ** (toun ขอ 2026-09-29 — กระดาษทรายหลายเบอร์ 180/600/800 ใต้หมวดวัสดุขัด): แบบเดิมหัวกลุ่มคือ**วัสดุตัวหนึ่ง** (เช่น "สีจริง" 18 ลิตร) แล้วเฉดมาต่อท้าย → ยอดของหัวถูกบวกเข้าไปด้วย. toun เปลี่ยนชื่อ "กระดาษทรายขัดน้ำ" (140) เป็น "กระดาษทราย" แล้วเพิ่ม "เบอร์ 180" (100) เข้ากลุ่ม ได้ **240 แทน 100** = "บวกเลขเข้าไปอีก" → ลบทิ้งหมด (**รวมรายการกระทรวงลำดับ 8 กระดาษทรายขัดน้ำไปด้วย** — ถามแล้วรอคำตอบ ดู `task.md` A4). แก้ที่**รูปแบบความคิด ไม่ใช่ schema**: ยังใช้ `report_group` ข้อความเดิม แต่ (1) `isSubGroup(key)` = มีวัสดุอย่างน้อย 1 ตัวชี้มา → หัวหมวดย่อยโชว์ได้ตั้งแต่รายการแรก (เดิมต้อง ≥2) (2) ช่องเลือกเสนอ**เฉพาะหมวดย่อยจริง** + "＋ สร้างหมวดย่อยใหม่…" — **เลิกเสนอวัสดุเดี่ยวเป็นหัวกลุ่ม** ต้นเหตุของการบวกซ้ำ · ถ้าพิมพ์ชื่อหมวดใหม่ซ้ำกับวัสดุที่มีอยู่ เตือนพร้อมยอดว่าจะถูกนับรวม (3) วัสดุที่ชื่อตรงกับหมวดย่อย (แบบ "สีจริง" เดิม) ยังนับ เพราะเป็นของจริง แต่ติดป้าย **"ยังไม่แยกเบอร์/เฉด"** ให้เห็นว่าเลขมาจากไหน (4) **ทำให้กรอกง่าย**: ช่องหมวดย่อยย้ายขึ้นบนสุด · เลือกแล้ว**ล็อกหมวดหมู่+หน่วย**ตามหมวดย่อย (ซ่อนปุ่มเพิ่ม/ลบหน่วยด้วย) · ชื่อพิมพ์ "กระดาษทราย " ไว้ให้ พิมพ์ต่อแค่ "เบอร์ 180" · ปุ่ม **"＋ เพิ่มรายการในหมวด…"** ท้ายหัวหมวด (มือถือ) / "＋ เพิ่มในหมวดนี้" (PC แถวรวม) เปิดฟอร์มที่ตั้งค่าให้ครบ · ห้ามตั้งชื่อรายการเหมือนชื่อหมวดย่อย. คำว่า "เฉด" บนหน้าจอเปลี่ยนเป็น "รายการ" เพราะใช้กับกระดาษทรายด้วย. ตัวอย่างจริงในฐาน: หมวดย่อย "กระดาษทราย" = เบอร์ 180 (100 แผ่น — แปลงจากตัวที่ toun สร้าง) + 600 + 800 (0 แผ่น) · ทดสอบ 26/26 + ชุดเดิม 219/219
- **ทำไมหมวดย่อยเริ่มต้นแบบ "ซ่อน" และจำไว้ใน localStorage** (toun ขอ 2026-09-30 — "ข้อมูลเยอะ ลากยาวในมือถือ"): สีจริงโตเป็น **43 เฉด** · หน้ามือถือยาว 10,088px · ซ่อนแล้วเหลือ 3,503px (สั้นลง ~2/3). มีระบบพับอยู่แล้วแต่ (1) เปิดค้างเป็นค่าเริ่มต้น (2) ปุ่มเป็นตัวหนังสือเล็ก "▾ ย่อ" ที่ไม่มีใครเห็น (3) ลืมทุกครั้งที่ปิดแอป (4) **ตาราง PC พับไม่ได้เลย**. ตอนนี้: เริ่มต้น**ซ่อน** · หัวหมวดยังโชว์ยอดรวม/มูลค่า/ป้ายใกล้หมดครบ (ซ่อนแค่รายการข้างใน) · ปุ่มจริง "▸ ดู 43 รายการ"/"▾ ซ่อน" สูง 36px + แตะทั้งหัวก็ได้ · แถบ "แสดง/ซ่อนทุกหมวดย่อย" เหนือรายการ · PC แถวรวมมีปุ่มเดียวกัน แถวลูกไม่ render เลยตอนซ่อน. **จำว่าเปิดหมวดไหนไว้ใน `localStorage` (`stock.sgOpen`)** ไม่ใช่ DB เพราะเป็นความสะดวกส่วนตัวของแต่ละเครื่อง ไม่ใช่ข้อมูลที่ต้องแชร์ — ห่อ try/catch ทุกจุด ถ้าเครื่องบล็อก storage ก็ยังใช้ได้แค่ไม่จำ. **กติกาที่สำคัญ: การค้นหา และตัวกรอง "ใกล้หมด" ไม่สนการซ่อน** เพราะทั้งสองคือคนขอดูรายการเจาะจง ถ้าซ่อนอยู่จะเหมือนหาไม่เจอ · เพิ่มรายการเข้าหมวดไหน → เปิดหมวดนั้นให้เองให้เห็นของที่เพิ่ง add. **กับดักที่เจอระหว่างทดสอบ**: ปุ่มที่ใส่ในช่องชื่อของตาราง PC ทำให้คอลัมน์ชื่อกว้างขึ้นจนปุ่ม รับเข้า/เบิกออก/ดู/ลบ ตกขอบขวา (ตาราง 1336px ในจอ 1174px) → ย้ายปุ่มลงบรรทัดใหม่ + ย้าย "หมวดย่อย N รายการ" ลงบรรทัดของตัวเอง ซึ่ง**แก้ตารางล้น 36px ที่มีมาตั้งแต่ 09-29 ไปด้วย** (เจอจากวัดทีละแถวทีละช่อง) · ทดสอบใหม่ 25/25 + ชุดเดิม 246/246 · ตรวจตารางที่จอ 1280/1366/1440/1920 พอดีทุกขนาด
- **ทำไมเลขลำดับรายงานกระทรวงนับอัตโนมัติ ไม่ใช้ `ministry_seq` ตายตัว** (toun ขอ 2026-10-15 — "เอาลำดับออกเลยดีไหม เพราะมันมั่วไปหมด"): เลขตายตัวมาจากฟอร์ม พ.ค. 15 บรรทัด พอแยกวัสดุเป็นหมวดย่อย (น้ำยาขัดเงา/ใบปัดขนแกะ/กระดาษทราย/สีพื้น) ตัวเดิมที่ถือเลขถูกปิด หมวดย่อยใหม่ไม่มีเลข → ตกไปท้ายรายงาน และตัวที่ไม่มีเลขได้ fallback `idx+1` ซึ่ง**ชนกับเลขจริง = เลขซ้ำในรายงาน**. เลขตายตัวต้องมีคนคอยดูแลทุกครั้งที่เพิ่ม/ลบ/แยกวัสดุ ซึ่งไม่มีใครทำ. ตอนนี้ `lineNumbers()` นับให้ทุกครั้ง: เรียง `catIndex(หมวด)` → ชื่อหมวด → `groupKey` (`localeCompare('th', {numeric:true})`) แล้วให้ 1..N · หมวดย่อยได้ 1 เลข · cache ตาม reference ของ `stockItems` (คำนวณใหม่เฉพาะตอนโหลดข้อมูลใหม่) · ใช้ตัวเดียวกันทั้งรายงานกระทรวง · คอลัมน์ # ตาราง PC · ลำดับหน้าตั้งต้นใหม่ · ตารางรายเดือน → **ไม่มีทางเลขไม่ตรงกันข้ามหน้า**. `saveStock` เลิกเขียน `ministry_seq` · **ไม่ได้ drop คอลัมน์** ค่าเดิมยังอยู่ ถ้าสำนักงานต้องการเลขตายตัวกลับมาก็ใช้ได้. **ผลที่ยอมแลก**: เลขไม่ตรงฟอร์ม พ.ค. และเลื่อนเมื่อเพิ่มวัสดุ — ยอมได้เพราะฟอร์ม iSingleForm ส่งเป็นรายเดือนทั้งชุด เลขเป็นแค่ลำดับบรรทัด ไม่ใช่รหัสวัสดุ · ทดสอบกับข้อมูลจริงจาก DB 18/18 (21 บรรทัด 1..21)
- **ทำไมเชื่อม Express ด้วย "ไฟล์ให้คีย์" ไม่ใช่ส่งเข้าอัตโนมัติ** (toun สั่ง 2026-10-15 — task.md B11 · พนักงานบัญชีคือพี่นา role office): Express นำเข้าจากภายนอกได้แค่**ข้อมูลหลัก** (สินค้า/ลูกค้า/ผู้ขาย) รายการประจำวันนำเข้าไม่ได้ และการเขียนไฟล์ .DBF ของ Express ตรง ๆ เสี่ยง**บัญชีพังแบบเงียบ** (ดัชนี/ยอดสะสมของ Express ไม่ถูกอัปเดตตาม) → ทำ**สรุปรายเดือนตามรหัสสินค้า**ให้บัญชีคีย์ ~20-40 บรรทัด. **แบ่งหน้าที่ชัด**: Express = ต้นทางการซื้อ (จากใบกำกับภาษี) · แอป = ต้นทางการเบิกใช้/นับของ → ไฟล์มี 3 ส่วน **จ่ายวัตถุดิบเพื่อผลิต** · **ปรับปรุงสินค้า** · **ยอดซื้อ "ไว้เทียบ ห้ามคีย์ซ้ำ"** (ถ้าคีย์ซ้ำ ต้นทุนนับสองรอบ) + แผ่นรายวัน + วิธีใช้. ตัวเลขมาจาก `monthlySeries` ชุดเดียวกับแท็บรายเดือน (เพิ่ม `adjValue` ต่อวัสดุ) → **ไฟล์กับหน้าจอไม่มีทางไม่ตรงกัน** · การยกเลิกลงกระเป๋าของแถวต้นฉบับตาม BUG39. `express_code` เป็นข้อความบน `stock_items` (ไม่มี CHECK) · **หลายวัสดุรหัสเดียวกันได้** (สีจริง 43 เฉดอาจเป็นสินค้าตัวเดียวใน Express) → รวมยอดตามรหัส ต้นทุน/หน่วย = มูลค่ารวม ÷ จำนวนรวม · หน่วยปนกันในรหัสเดียว = เตือน. **วัสดุที่ยังไม่มีรหัสยังอยู่ในไฟล์** (แดง "ยังไม่มีรหัส") ไม่ถูกตัดทิ้ง — การเบิกที่หลุดจากไฟล์เงียบ ๆ = ต้นทุนขายต่ำกว่าจริงที่ไม่มีใครตามเจอ · วนจาก ledger ของเดือน ไม่ใช่จากวัสดุที่ยังใช้งาน → ของที่ลบไปแล้วแต่เคยเบิกยังไปถึงบัญชี (ไม่ติดข้อจำกัด B5). **สิทธิ์**: เปิดหน้าต่าง/ดาวน์โหลด = `canSeeMoney()` (มีต้นทุน) · แก้รหัส = `manageDataAdd` (เหมือนแก้วัสดุ) — ไม่สร้างธงใหม่ เพราะพี่นามีทั้งสองอยู่แล้ว. หน้าจับคู่มีช่อง "รหัสทั้งหมวด" ต่อหมวดย่อย + บันทึกเป็น 1 UPDATE ต่อรหัส (`.in('id', ids)`). **ชื่อไฟล์เป็นภาษาอังกฤษ** `Express-stock-YYYY-MM.xlsx` เพราะชื่อไทยออกมาเป็น "download" ในเบราว์เซอร์ทดสอบ (ไม่ได้พิสูจน์ว่าเครื่องจริงเป็นด้วย แต่กันไว้ไม่เสียอะไร) · ทดสอบ 62/62 อ่านไฟล์ .xlsx ที่ดาวน์โหลดจริงกลับมาตรวจทีละช่อง + ชุดเดิม 310 ข้อ
- **ทำไมแยก "ดูผู้ใช้" (`manageUsers`) กับ "แก้ผู้ใช้" (`editUsers`) และรหัส admin ซ่อนด้วย role ไม่ใช่ธง** (toun สั่ง 2026-10-26 — **แทนข้อ "ตั้งค่าผู้ใช้งาน admin เท่านั้น" ของ 08-25**): toun: "ยกทุกอย่างให้ admin ทำได้คนเดียว คือแก้ไขได้ · สุรชัยกับพนักงานออฟฟิศเห็นรหัสได้ปกติ แต่จะไม่เห็นของแอดมินเด็ดขาด". ตรวจแล้วพบว่าหน้า ERP ล็อก admin-only ไว้ถูกแล้ว **แต่หน้า PO มือถือ (👁 ในจัดการ → ผู้ใช้) กับ PO คอม (ฟอร์มแก้ผู้ใช้เติม PIN จริง) ยังเปิดให้หัวหน้าเห็นและแก้ PIN ทุกคนรวมของ admin** — ล็อกไว้ประตูเดียวจาก 3 ประตู. ตอนนี้กติกาเดียวกันทั้ง 3 หน้า: `manageUsers` = เห็นรายชื่อ + รหัสของคนอื่น (admin/supervisor/office — DB เปิด office เพิ่ม) · `editUsers` (ใหม่) = เพิ่ม/แก้/ลบ/เปลี่ยนรหัส (admin เท่านั้น สลับได้ในแท็บสิทธิ์) · **`canSeePinOf(u)`/`canEditUser(u)`: ถ้าเป้าหมายเป็น admin ต้องเป็น admin เท่านั้น — role check โดยตั้งใจ ไม่ใช่ธง** เพราะถ้าเผลอแจกธงนี้ไป = คนอื่นยึดบัญชีเจ้าของได้ (หลักเดียวกับแถว admin ในตารางสิทธิ์ที่ล็อกด้วย code). กั้น 2 ชั้นเหมือนทุกครั้ง: ซ่อนปุ่ม + ฟังก์ชัน (`editUser`/`deleteUser`/`openUserModal`/`openPinModal`/`savePin`/submit) ปฏิเสธเอง. **รหัส admin ไม่ถูกโหลดมาที่เครื่องคนอื่นเลย**: แยก query เป็นชื่อ (ไม่มีคอลัมน์ pin) + PIN (`neq('role','admin')` เมื่อไม่ใช่ admin) — ไม่ใช่แค่ไม่แสดง เพราะ `data-pin` / ตัวแปรในหน่วยความจำอ่านได้ด้วย "inspect". **แก้ของค้างไปด้วย**: ฟอร์มผู้ใช้ใน PO มือถือ/คอมยังรับ PIN **4 หลัก** (ตั้งแล้วล็อกอินไม่ได้ เพราะแป้นเป็น 6 หลักตั้งแต่ 09-09) → ใช้ `PIN_LEN` · **activity_log ของ PO เคยเขียน PIN เก่า→ใหม่เป็นตัวเลขจริง** → เปลี่ยนเป็น "เปลี่ยนแล้ว" (ERP ทำถูกอยู่แล้ว) — **ใน DB ยังมี 4 แถวเก่าที่มี PIN อยู่ รอ toun อนุญาตลบ** · ERP เช็ค PIN ซ้ำกับฐานจริงด้วย ไม่ใช่แค่รายชื่อในหน้า (คนที่ไม่ใช่ admin ไม่มีรหัส admin ในหน่วยความจำ). **ข้อจำกัด (ยังไม่แก้)**: ทั้งหมดนี้กั้นที่หน้าจอ — ตาราง `users` ยังอ่านได้ด้วย anon key สาธารณะ ใครรู้เทคนิคยังดึง PIN ได้ ต้องย้าย login ไปฝั่ง server (task.md ความปลอดภัยระดับ 1). ไม่ต้อง migrate schema · migration `users_view_vs_edit_permissions` (role_permissions) · ทดสอบใหม่ `tests/users.test.js` 88/88 (5 role × 3 หน้า) · **shim แก้ให้คืน copy + เฉพาะคอลัมน์ที่ขอ** เหมือน API จริง — เวอร์ชันเก่าคืนทุกคอลัมน์ทำให้เทสต์ "ไม่โหลดรหัส admin" ผ่านหลอก ๆ
- **ทำไมสำรองข้อมูลไว้บน GitHub แบบล็อกกุญแจ และกฎเรื่องกุญแจ** (toun สั่ง 2026-12-25 — "อย่าให้ข้อมูลหายเด็ดขาด · บอกฉันเสมอว่ากุญแจคืออะไร"): repo สาธารณะแต่ข้อมูลมี PIN/ราคา/ลูกค้า → เข้ารหัสด้วย `age` กุญแจสาธารณะอยู่ใน repo กุญแจลับอยู่กับ toun คนเดียว. **บทเรียน: กุญแจดอกแรกหายไปกับ container** เพราะเก็บใน scratchpad รอส่งตอนจบ → **กฎ: สร้างกุญแจแล้วส่งไฟล์ให้ toun ก่อนเปิดใช้เสมอ** และทุกครั้งที่พูดถึงกุญแจให้บอก**เลขกุญแจ** (8 ตัวท้ายของกุญแจสาธารณะ ตอนนี้ `yseg75lu` — โชว์ได้ เปิดไฟล์ไม่ได้). job **อ่านอย่างเดียว** (ยกเว้นลบ `client_errors` ที่เก่ากว่า 60 วัน) · push ไฟล์สำรองก่อนขั้นตอนแจ้งเตือนทุกอัน · รันซ้ำวันเดียวกันไม่ทับไฟล์เดิม · issue ไม่ใส่ข้อความ error เพราะอาจมีชื่อลูกค้า · `restore.sql` ใส่คืนเฉพาะแถวที่หาย ไม่ทับของที่มี. **เพิ่มตารางใหม่ต้องเพิ่มใน `backup.py` + `open_backup.py` + `db/schema-snapshot.sql`** ไม่งั้นไม่ถูกสำรอง · รายละเอียด `docs/BACKUP.md`
- ~~**ทำไม `viewERP` ครอบ `stock.html` ด้วย**~~ (เลิกใช้ 2026-09-25 — ดูข้อบน): stock เป็นโมดูลใต้ ERP เข้าถึงได้จากหน้า ERP เท่านั้น และแสดง**ต้นทุนกับราคาผู้ขาย**ซึ่งเป็นข้อมูลเชิงพาณิชย์ สิทธิ์ `stockIn/Out/...` เดิมคุมแค่ "แก้ได้ไหม" ไม่ได้คุม "เห็นได้ไหม" — ใช้ธงเดียวกันทั้งสองหน้าจึงตรงกับที่ toun สั่งว่า "เข้าหน้า ERP ได้เฉพาะคนที่มีสิทธิ์"
- **ข้อจำกัดที่ยอมรับไว้**: ถ้า admin ปิด `viewERP` ระหว่างที่คนนั้น**เปิดหน้า ERP ค้างอยู่** เขาจะยังใช้ได้จนกว่าจะรีเฟรช (ตรวจตอนเข้าเท่านั้น ไม่ได้ตรวจซ้ำเป็นระยะ) — รับได้เพราะเป็นการกั้นการมองเห็น ไม่ใช่การกั้นการเขียนข้อมูล ซึ่งมีสิทธิ์ `stockIn/Out/Adjust` คุมอีกชั้นที่ server อยู่แล้ว
- **ทำไม ERP เป็นไฟล์แยก ไม่ใช่แก้ po-mobile/po-desktop**: คนงานใช้ PO อยู่ทุกวันบน production — การเพิ่มโมดูลใหม่เข้าไปในไฟล์เดิมเสี่ยงพังของที่ใช้งานอยู่. `erp.html`/`stock.html` เป็นไฟล์ใหม่ล้วน merge เข้า main ได้โดย `git diff` ของไฟล์ PO เดิม**ว่างเปล่า** = พิสูจน์ได้ว่าไม่กระทบ. `index.html` ก็ไม่แตะ คนงานเปิด URL เดิมเข้า PO เหมือนเดิม. ต่อยอด decision เดิม "PC/Mobile แยกไฟล์เพื่อ isolation" ไปอีกขั้น
- **~~ทำไม "ตั้งค่าผู้ใช้งาน" ใน ERP เป็น admin เท่านั้น ไม่ใช่ `manageUsers`~~ (แทนที่แล้ว 2026-10-26 — ดูข้อ "แยกดูผู้ใช้กับแก้ผู้ใช้")** (toun สั่ง 2026-08-25): หน้านี้ **แสดงรายชื่อทุกคนพร้อมความยาวรหัสของแต่ละคน** ซึ่งเป็นข้อมูลที่ช่วยเดารหัสได้ (รู้ว่าใครใช้ 4 หลัก = เดา 10,000 แบบ ไม่ใช่ 1,000,000) และเปลี่ยนรหัสคนอื่นได้ = **สวมสิทธิ์เป็นคนนั้นได้ทันที** ธงนี้จึงกว้างเกินไปเมื่อ `manageUsers` เปิดให้ supervisor/office ด้วย. ใช้ `currentUser.role === 'admin'` ตรง ๆ เหมือนแท็บ 🔐 สิทธิ์ ใน stock.html. กั้น **3 ชั้น** ตามบทเรียน `enforceERPAccess`: ซ่อนการ์ด + ซ่อนเมนูแถบซ้าย (`.role-admin-only`) · `openUserSettings()` ปฏิเสธ + เขียน `user_settings_denied` ลง activity_log · `openPinModal()` / `savePin()` ปฏิเสธซ้ำ — **ซ่อนปุ่มไม่ใช่การล็อกประตู**
- **ผลที่ยอมแลก**: คนอื่นเปลี่ยนรหัสตัวเองไม่ได้แล้ว ต้องให้ admin ตั้งให้ทุกคน. เดิมเปิดให้เปลี่ยนของตัวเองเพราะ "รหัสที่เปลี่ยนไม่ได้คือรหัสที่สุดท้ายจะถูกบอกต่อ" แต่ toun สั่งชัดว่าคนอื่น **เห็นไม่ได้เลย** — และโรงงานนี้มีผู้ใช้ 10 คน admin ตั้งให้เองไหว ถ้าอนาคตคนเยอะขึ้นค่อยทำหน้า "เปลี่ยนรหัสของฉัน" แยกที่ไม่โชว์รายชื่อคนอื่น
- **ทำไมปุ่ม 👁 ดูรหัสจริงถึงใส่ได้ ทั้งที่เพิ่งบอกว่ารายชื่อ+ความยาวรหัสเป็นข้อมูลอ่อนไหว** (toun ขอ 2026-08-25): เหตุผลที่เคยกั้นคือ **ใครเห็น** ไม่ใช่ **เห็นอะไร** — พอหน้านี้เป็น admin เท่านั้นแล้ว คนที่อ่านได้ก็คือคนที่ตั้งรหัสให้ทุกคนอยู่แล้ว ปุ่มดูรหัสจึงไม่เพิ่มอำนาจอะไรใหม่ แต่ช่วยตอนบอกรหัสให้พนักงานทางโทรศัพท์. ป้องกันเท่าที่ควร: ดีฟอลต์ปิดหมด · เปิดทีละแถว · **กดปิดหน้าต่างแล้วล้าง `usShown` ทิ้ง** เพื่อให้คนที่เปิดหน้านี้ครั้งถัดไปต้องกดขอเองใหม่ ไม่ใช่รับมรดกจอที่เปิดค้างไว้
- **ทำไมหัวข้อหมวดใช้โครงเดียวกับ `.cat-section-head` ใน stock.html**: เป็นรายการที่แบ่งกลุ่มเหมือนกัน (หมวดวัสดุ ↔ ตำแหน่ง) — ก๊อป token เดิมทั้งชุด (13px/800/`--ink-2` + meta 11.5px/`--ink-3` + margin `16px 2px 8px`) แทนที่จะคิดขนาดใหม่ ตามกฎ design consistency. เรียงจากอำนาจมากไปน้อย (admin → หัวหน้า → office → ผู้จัดการ → พนักงาน) และ role ที่ไม่รู้จักตกไปท้ายสุด **ไม่หายไปเฉย ๆ**
- **ทำไมแถวต้องพับบรรทัดบนจอแคบ**: ชื่อ + รหัส + 👁 + ปุ่มเปลี่ยนรหัส เรียงแถวเดียวกินความกว้างคงที่ ~230px บน iPhone SE (320px) เหลือให้ชื่อไม่ถึง 50px — ชื่อยาวอย่าง "พนักงานส่ง/รับของ น้ำเป็ล" จะบี้จนอ่านไม่ออก. `flex-wrap` + `.us-who { flex: 1 1 100% }` ที่ ≤430px ดันชื่อขึ้นบรรทัดของตัวเอง
- **บทเรียนเรื่องการตั้งชื่อปุ่ม: "ตั้งต้นใหม่" ถูกอ่านว่า "ล้างก่อน แล้วค่อยกรอกทีหลัง"** (2026-09-25): toun เข้าใจลำดับผิดโดยธรรมชาติ — คิดว่าต้องล้างให้ว่างก่อน แล้วไปเดินนับ แล้วเอาตัวเลขมาใส่ช่อง "นับสต๊อก" ทั้งที่หน้าตั้งต้น**ขอยอดที่นับได้ตั้งแต่ตอนกดอยู่แล้ว**. ไม่ใช่ความผิดของ toun — **คำว่า "reset/ล้าง" สื่อถึงการทำให้ว่าง ไม่ได้สื่อว่ามันขออะไรกลับ** พอปุ่มหนึ่งทำสองอย่างในจังหวะเดียว (ล้าง + ตั้งค่าใหม่) ชื่อที่เน้นครึ่งแรกจะทำให้คนวางแผนงานผิดลำดับ. **สิ่งที่ code ทำไว้ถูกแล้ว** (กรอกก่อนล้างในหน้าจอเดียว ปลอดภัยกว่า) แต่ถ้าเจอคนเข้าใจผิดซ้ำอีก ให้แก้ที่**ข้อความบนหน้าจอ** — เขียนหัวข้อทำนอง "กรอกยอดที่นับได้ → ระบบจะล้างของเก่าแล้วเริ่มจากตัวเลขนี้" ไม่ใช่แก้ลำดับการทำงาน. บทเรียนทั่วไป: **ถ้าผู้ใช้อธิบายลำดับการใช้งานกลับด้านกับที่เราออกแบบ แปลว่าชื่อหรือคำอธิบายบนจอสื่อผิด ไม่ใช่ผู้ใช้อ่านไม่ละเอียด**
- **ทำไมต้องมีทั้ง "นับสต๊อก" และ "ตั้งต้นใหม่" ไม่ใช่เลือกอย่างใดอย่างหนึ่ง** (toun ถาม 2026-09-09): เป็นคนละปัญหากันคนละเรื่อง. **นับสต๊อก** = ปรับยอดให้ตรงของจริง **เก็บประวัติไว้** → เขียน `adjust` ทีละแถว รายงานเดือนที่ปิดไปแล้วไม่ขยับ · เป็นงานประจำที่ทำได้ตลอดไป. **ตั้งต้นใหม่** = ล้าง ledger แล้วเริ่มนับ 1 → ถูกต้องแค่**ครั้งเดียว** ตอนนี้ ขณะที่ข้อมูลยังเป็นของที่กรอกไว้ตอนสร้างระบบ (ตรวจฐานจริง 2026-09-09: **วัสดุปลอม 6 รายการ** ที่ไม่มี `ministry_seq` · รับเข้าที่เลขใบส่งของเป็น "2" · เบิกสีพื้น 111 ลิตรที่ไม่เคยเกิด · และ **5 รายการมี qty แต่ไม่มี ledger รองรับเลย**) ถ้าเอาไปใช้หลังเริ่มเก็บจริง = ทำลายหลักฐานที่รายงานกระทรวงยืนอยู่บน
- **ทำไมกันปุ่มล้างด้วย "พิมพ์คำ" ไม่ใช่แค่ confirm()**: กล่อง confirm กดผ่านได้ด้วยนิ้วเดียวโดยไม่ต้องอ่าน — เหมือนที่ BUG41 สรุปไว้ตอนยอดติดลบ. บังคับพิมพ์ **"ล้างข้อมูล"** ทำให้ต้องใช้สมองอีกชั้น และปุ่มจะกลับมาล็อกเองทุกครั้งที่ออกจากแท็บแล้วกลับมา (ไม่ให้ค้างติดอาวุธไว้ให้คนถัดไป). ซ้อนอีก 3 ชั้น: `role === 'admin'` ตรง ๆ **โดยตั้งใจไม่ทำเป็น permission flag** เพราะ flag มีไว้แจก · server ปฏิเสธถ้าไม่ส่ง `p_confirm='RESET-STOCK'` · และ**ดาวน์โหลด Excel สำรองทั้ง ledger ให้ก่อน ถ้าสำรองไม่สำเร็จจะไม่ล้าง** — เปลี่ยนงานที่ย้อนไม่ได้ ให้เป็นแค่งานที่กู้คืนลำบาก
- **ทำไมแยก `movementRows(from,to)` ออกจาก `dailyRows()`**: ไฟล์สำรองก่อนล้างต้องเป็น ledger ทั้งก้อน แต่ `xlRowFromMovement()` กินแถวรูปแบบ**หน้าจอ** (`{mv, day, delta, kind, name, unit}`) ไม่ใช่แถวดิบจาก DB — ตอนแรกผมส่ง `allMovements` ตรง ๆ ไฟล์สำรองเลยพังเงียบ ๆ แล้ว**การล้างก็ถูกยกเลิกตามที่ออกแบบไว้** (เจอจากเทสต์ ไม่ใช่จากอ่านโค้ด). แทนที่จะเขียนสูตร delta ซ้ำ ดึงตัวสร้างแถวออกมาเป็นฟังก์ชันกลาง — รายวัน · Excel export · ไฟล์สำรอง ใช้โค้ดชุดเดียวกัน ไม่มีทาง drift
- **6 หลักเท่านั้น — เลิกรองรับ 4 หลักถาวร** (toun สั่ง 2026-09-09): ระบบผสม 4/6 หลักมีไว้เพื่อ**ช่วงเปลี่ยนผ่าน**เท่านั้น พอ toun ตัดสินใจย้ายทุกคนเป็น 6 หลัก กลไกที่ค้ำระบบผสมก็หมดหน้าที่และถูกลบทิ้งทั้งชุด: `PIN_MIN/PIN_MAX` → `PIN_LEN = 6` · ตัวลองล็อกอินที่หลักที่ 4 (`tentative`) · ตัวจับเวลา 1.5 วิ (`pinTentativeMiss`) · กฎห้ามรหัสขึ้นต้นเหมือนกันใน `pinClash`. **เหตุผลที่กฎ prefix ไปได้ ไม่ใช่เพราะเลิกอันตราย แต่เพราะสิ่งที่มันกันหายไป** — แป้นไม่ยิงที่หลักที่ 4 อีกแล้ว รหัส 4 หลักที่ค้างอยู่จึงไม่มี "4 ตัวแรก" ให้ไปบังของใคร ถ้ายังเก็บกฎไว้จะกลายเป็นตัวปฏิเสธรหัส 6 หลักที่ถูกต้องโดยไม่มีเหตุผล. เหลือกฎเดียวที่ยังจำเป็น: **ห้ามรหัสซ้ำกันตรง ๆ** เพราะ login หาคนจากรหัสอย่างเดียว
- **ผลที่ยอมแลก + วิธีที่เลือกรับมือ**: ตอน deploy มีพนักงาน **5 คนยังใช้รหัส 4 หลัก** (delivery/production/qc1/qc2/qc3) — **เข้าระบบไม่ได้ทันทีจนกว่า admin จะตั้งรหัสใหม่ให้**. ไม่ปล่อยให้ admin ไปไล่หาเอง: หน้าตั้งค่าผู้ใช้งานนับให้เลยว่าเหลือกี่คน + ตีกรอบแดงเฉพาะแถวนั้น + เขียนในแถวว่า "เข้าระบบไม่ได้ ต้องตั้งรหัสใหม่" (`.us-row.is-stale`). **หลักการ: ถ้า deploy แล้วมีคนใช้งานไม่ได้ หน้าจอที่แก้ปัญหานั้นได้ต้องบอกเองว่าใครบ้าง ไม่ใช่ให้ไปอ่านใน chat**
- **ทำไมแป้น PIN ต้องโชว์ครบ 6 จุดตั้งแต่แรก ไม่ใช่โผล่เพิ่มตอนพิมพ์หลักที่ 5** (toun สั่ง 2026-09-09): ตอนทำระบบผสม 4/6 หลัก ผมให้จุดที่ 5-6 ซ่อนไว้ก่อนแล้วโผล่มาเมื่อพิมพ์เกิน 4 — คิดว่าเป็นการ "ไม่หลอกคนที่ใช้ 4 หลักว่าต้องพิมพ์ 6" แต่ผลจริงตรงกันข้าม: **หน้าจอบอกว่า "ใส่ PIN 4 หลัก" พร้อมจุด 4 จุด คนที่ถือรหัส 6 หลักจะคิดว่าตัวเองจำผิดหรือระบบยังไม่อัปเดต** และการมีของโผล่มากลางคันทำให้ layout ขยับใต้นิ้ว. โชว์ครบ 6 ตั้งแต่แรก = แป้นบอกความจริงว่ารับได้ถึง 6 หลัก ส่วนคนที่ใช้ 4 หลักยังเข้าได้ทันทีที่หลักที่ 4 เหมือนเดิม (ตรรกะ `PIN_MIN`/`PIN_MAX` ไม่แตะเลย เปลี่ยนแค่การแสดงผล) · ข้อความใต้จุดแก้เป็น "4 หรือ 6 หลัก" ทั้ง 4 ไฟล์
- **ทำไมแถบเมนูซ้ายต้องตัดสินใจเองตอน render ไม่รอ `applyPermissions`**: `renderDkNav()` วาดใหม่ทุกครั้งที่ข้อมูลรีเฟรช ถ้าปล่อยให้ปุ่มโผล่มาก่อนแล้วรอ `applyPermissions` มาซ่อน จะ**เห็นแวบ ๆ ทุกครั้งที่รีเฟรช** — ใส่ `style="display:none"` ตั้งแต่ตอนสร้าง string แล้วยังติดคลาส `.role-admin-only` ไว้เป็นชั้นสอง

## Context ธุรกิจ
- โรงงานพ่นสี ABS/PP ชิ้นส่วนยานยนต์
- ปริมาณงาน ~2,000-3,000 ชิ้น/เดือน
- ใช้งานภายในออฟฟิศ + ลูกน้อง
- พนักงานประจำ 2-3 จุด: จุดรับของ, จุด QC/ผลิต, จุดส่งของ
- เจ้าของ (toun) = Admin เห็นทุกอย่าง
