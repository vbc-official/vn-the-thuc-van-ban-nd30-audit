#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "501",
  "slug": "vn-the-thuc-van-ban-nd30-audit",
  "title": "Kiểm tra và Chuẩn hóa Kỹ thuật Trình bày Văn bản Hành chính theo Nghị định 30/2020/NĐ-CP",
  "description": "Kiểm soát 100% thông số khổ giấy A4 (210 x 297 mm), định lề (trên/dưới 20-25 mm, trái 30-35 mm, phải 15-20 mm), phông Times New Roman Unicode TCVN 6909:2001 cỡ 13-14 chữ đen, đánh số trang Ả Rập canh giữa lề trên ẩn trang 1 và 9 thành phần thể thức Phụ lục I Nghị định 30/2020/NĐ-CP.",
  "category": "Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại văn bản",
      "detail": "Công văn, Quyết định, Tờ trình, Báo cáo, Thông báo, Biên bản hoặc Quy chế."
    },
    {
      "field": "Cơ quan/Tổ chức ban hành",
      "detail": "Tên cơ quan chủ quản (nếu có) và tên đầy đủ của cơ quan/doanh nghiệp ban hành."
    },
    {
      "field": "Nội dung dự thảo",
      "detail": "Toàn văn nội dung dự thảo, danh sách căn cứ pháp lý, bảng biểu (nếu có) và nơi nhận."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn hóa khổ giấy, định hướng và lề trang A4",
      "actions": [
        "Thiết lập khổ giấy A4 (210 mm x 297 mm) trình bày theo chiều dài (portrait); chỉ xoay ngang (297 mm x 210 mm) đối với bảng biểu rộng không tách phụ lục riêng.",
        "Cài đặt lề trang: lề trên 20-25 mm, lề dưới 20-25 mm, lề trái 30-35 mm, lề phải 15-20 mm."
      ]
    },
    {
      "stepTitle": "Thiết lập phông chữ, bảng mã và kỹ thuật đánh số trang",
      "actions": [
        "Áp dụng phông chữ Times New Roman, bảng mã Unicode (TCVN 6909:2001), màu chữ đen tuyệt đối.",
        "Nội dung chính dùng cỡ chữ 13 hoặc 14, kiểu chữ đứng; lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; giãn đoạn tối thiểu 6 pt.",
        "Đánh số trang bằng chữ số Ả Rập (2, 3, 4...), cỡ 13-14, kiểu đứng, canh giữa lề trên và ẩn số trang 1."
      ]
    },
    {
      "stepTitle": "Kiểm tra 9 thành phần thể thức Phụ lục I Nghị định 30/2020/NĐ-CP",
      "actions": [
        "Kiểm tra Quốc hiệu (12-13 pt in hoa đậm) và Tiêu ngữ (13-14 pt đậm) kèm đường kẻ ngang nét liền bằng độ dài dòng chữ.",
        "Kiểm tra Tên cơ quan ban hành (12-13 pt in hoa đậm, đường kẻ ngang dưới dài 1/3 đến 1/2), Số/ký hiệu (13 pt đứng), Địa danh và ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0 phía trước).",
        "Kiểm tra phần Ký ban hành, Chức vụ người ký, Nơi nhận (11 pt đứng, kết thúc bằng dấu ./.) và xuất bản in PDF kiểm tra tràn trang."
      ]
    }
  ],
  "rules": [
    "Lề trang chuẩn: Trên 20-25 mm | Dưới 20-25 mm | Trái 30-35 mm | Phải 15-20 mm.",
    "Số trang: chữ số Ả Rập, cỡ 13-14, đứng, canh giữa lề trên, ẩn số trang 1 (Different First Page).",
    "Ngày tháng năm: ngày 01-09 và tháng 01, 02 bắt buộc viết 2 chữ số (ví dụ: ngày 05 tháng 02 năm 2026)."
  ],
  "pitfalls": [
    "Quên ẩn số trang 1 hoặc đặt số trang ở lề dưới thay vì canh giữa lề trên.",
    "Dùng phông Arial/Calibri/VNI-Times hoặc gõ sai cỡ chữ trích yếu Công văn (12-13 pt đứng).",
    "Đánh số chữ ký hoặc để chữ ký mồ côi đứng một mình sang trang mới."
  ],
  "checklist": [
    "Văn bản đạt chuẩn 100% thông số A4, lề, phông Times New Roman 13-14 và số trang ẩn trang 1",
    "Đầy đủ Quốc hiệu, Tiêu ngữ, Số/ký hiệu, Địa danh ngày tháng, Trích yếu, Nơi nhận kết thúc ./."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
