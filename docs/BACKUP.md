# 🛡️ สำรองข้อมูล — เก็บที่ไหน เปิดยังไง กู้คืนยังไง

| | |
|---|---|
| สำรองเมื่อไหร่ | ทุกคืน ~01:47 น. (GitHub Actions: `nightly-backup`) — อาจช้าได้ถ้า GitHub คิวยาว |
| เก็บที่ไหน | branch [`backup`](https://github.com/tounST/po-tracker/tree/backup) |
| เก็บนานแค่ไหน | ทุกวันย้อนหลัง 60 วัน + ไฟล์แรกของทุกเดือนเก็บตลอด |
| กุญแจ | ไฟล์ `po-tracker-backup-key.txt` อยู่กับ toun เท่านั้น · **เลขกุญแจปัจจุบัน `yseg75lu`** (สร้าง 2026-12-25) |
| ดูสถานะ | คลังสต๊อก → 🔐 ผู้ดูแล → การ์ด "สำรองข้อมูล & ข้อผิดพลาด" |

**มีครบ 9 ตาราง** (PO · ชิ้นงาน · สต๊อก · ประวัติสต๊อก · ผู้ใช้ · สิทธิ์ · master data · ประวัติการใช้งาน · error)
**ไม่มี: รูปถ่าย** (ใบส่งของ / QC) — ณ 2026-12-25 ยังไม่มีรูปในระบบเลย ถ้าเริ่มใช้รูปต้องเพิ่มการสำรองรูป

## กฎ
- ❌ ห้ามเอากุญแจลับ (บรรทัด `AGE-SECRET-KEY-…`) ใส่ repo / issue / log — repo เป็นสาธารณะ
- เพิ่มตารางใหม่ใน DB → เพิ่มใน `TABLES` (`backup.py`) + `RESTORE_ORDER` (`open_backup.py`) + อัปเดต `db/schema-snapshot.sql`
- เปลี่ยนกุญแจ: สร้างใหม่ด้วย `age-keygen` → **ส่งไฟล์ให้ toun ก่อน** → ค่อยแก้ `backup-recipient.txt` · ไฟล์สำรองเก่ายังต้องใช้กุญแจดอกเก่า ห้ามทิ้ง
- Claude ไม่มีกุญแจเก็บไว้ข้าม session — ตอนกู้คืนต้องขอไฟล์จาก toun

## กู้คืน (toun: ส่งไฟล์กุญแจให้ Claude แล้วบอกว่า "กู้ข้อมูลของวันที่ …")
```bash
git fetch origin backup && git show FETCH_HEAD:daily/YYYY-MM/backup-YYYY-MM-DD.json.gz.age > /tmp/b.age
python3 scripts/backup/open_backup.py /tmp/b.age po-tracker-backup-key.txt /tmp/open   # นอก repo เท่านั้น
```
ได้ CSV เปิดใน Excel ได้ + `restore.sql`

1. **แถวหาย (ลบผิด)** — รัน `restore.sql` ได้เลย ใส่คืน**เฉพาะแถวที่ไม่มี** ไม่ทับ ไม่ลบของที่มีอยู่
2. **แถวยังอยู่แต่ค่าผิด** — `restore.sql` ไม่แก้ให้ ต้องเทียบกับ CSV แล้วแก้เป็นราย ๆ
3. **ฐานหายทั้งก้อน** — ฐานใหม่: รัน `db/schema-snapshot.sql` ก่อน แล้ว `restore.sql` แล้วสร้าง bucket รูป 2 อัน
4. ก่อนกู้คืนทุกครั้ง: กดสำรองสภาพปัจจุบันก่อน (Actions → nightly-backup → Run workflow) และถาม toun ก่อนเสมอ

⚠️ หลังกด "ตั้งต้นใหม่" อย่ารัน `restore.sql` ของก่อนหน้านั้นทั้งไฟล์ — ประวัติทดลองที่ตั้งใจล้างจะกลับมา
