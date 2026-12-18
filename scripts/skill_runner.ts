import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "391",
  "slug": "agr-esg-report-sme-supplychain",
  "title": "Lập Báo cáo phát triển bền vững (ESG) cho doanh nghiệp SME chuỗi FDI",
  "description": "Hướng dẫn doanh nghiệp vừa và nhỏ (SME) trong chuỗi cung ứng FDI và xuất khẩu xây dựng Báo cáo ESG tinh gọn theo chuẩn GRI / VSME, thiết lập bộ chỉ số E-S-G cốt lõi, chính sách nội bộ và trả lời bảng đánh giá nhà cung cấp (EcoVadis, Sedex SMETA).",
  "category": "Nông nghiệp, OCOP, HTX & ESG Xanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Ngành nghề & khách hàng FDI",
      "detail": "Lĩnh vực hoạt động, quy mô nhân sự/doanh thu và yêu cầu cụ thể từ khách hàng (GRI, EcoVadis hay bảng câu hỏi riêng)."
    },
    {
      "field": "Số liệu Môi trường (E)",
      "detail": "Tiêu thụ điện, nước, nhiên liệu, lượng rác thải sinh hoạt/nguy hại, nước thải và các sáng kiến tiết kiệm năng lượng."
    },
    {
      "field": "Số liệu Xã hội (S)",
      "detail": "Cơ cấu nhân sự (nam/nữ), tỷ lệ tham gia BHXH, số giờ đào tạo bình quân, số vụ tai nạn lao động, chính sách phúc lợi."
    },
    {
      "field": "Tài liệu Quản trị (G)",
      "detail": "Bộ quy tắc ứng xử (Code of Conduct), chính sách chống hối lộ/tham nhũng, kênh tiếp nhận khiếu nại và bảo mật dữ liệu."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Đánh giá trọng yếu (Materiality Assessment) cho quy mô SME",
      "actions": [
        "Khảo sát nhanh kỳ vọng của 3 nhóm bên liên quan chính: Khách hàng FDI/nhập khẩu, Người lao động và Cơ quan quản lý địa phương.",
        "Chọn lọc 6-10 chủ đề trọng yếu nhất (ví dụ: Phát thải KNK & Năng lượng, Quản lý nước/rác thải, An toàn vệ sinh lao động, Phúc lợi nhân sự, Đạo đức kinh doanh) thay vì ôm đồm hàng trăm chỉ số."
      ]
    },
    {
      "stepTitle": "Thiết lập bộ KPI E-S-G cốt lõi và thu thập dữ liệu năm cơ sở",
      "actions": [
        "Chuẩn hóa công thức đo lường cho các chỉ số bắt buộc: Cường độ năng lượng (kWh/sản phẩm), Tỷ lệ tái chế rác thải (%), Tần suất tai nạn lao động (LTIFR), Tỷ lệ nghỉ việc, Tỷ lệ lao động nữ.",
        "Thu thập số liệu thực tế tối thiểu 1-2 năm gần nhất từ các phòng ban (Nhân sự, EHS, Bảo trì, Kế toán)."
      ]
    },
    {
      "stepTitle": "Ban hành bộ Chính sách ESG nền tảng (ESG Policies)",
      "actions": [
        "Soạn thảo các chính sách ngắn gọn, có chữ ký ban hành của Giám đốc: Chính sách Môi trường, Chính sách Lao động & Nhân quyền (cấm lao động trẻ em/cưỡng bức), Bộ Quy tắc ứng xử nhà cung cấp và Chính sách chống tham nhũng.",
        "Truyền thông và lưu bằng chứng đào tạo các chính sách này cho toàn thể nhân viên."
      ]
    },
    {
      "stepTitle": "Soạn thảo Báo cáo ESG tinh gọn theo cấu trúc GRI / VSME",
      "actions": [
        "Viết báo cáo gồm 5 phần rõ ràng: Thông điệp lãnh đạo, Hồ sơ doanh nghiệp & Chuỗi giá trị, Phân tích trọng yếu, Kết quả thực hiện E-S-G (kèm bảng số liệu so sánh), và Mục tiêu năm tới.",
        "Đính kèm Bảng chỉ mục tham chiếu (GRI Content Index hoặc VSME Mapping) để đối tác FDI tra cứu nhanh."
      ]
    },
    {
      "stepTitle": "Chuyển hóa dữ liệu sang hồ sơ EcoVadis / Sedex và công bố",
      "actions": [
        "Đóng gói các chính sách, số liệu KPI và bằng chứng hành động (hóa đơn, chứng nhận, ảnh hiện trường) đúng định dạng mà cổng EcoVadis hoặc đánh giá viên SMETA yêu cầu.",
        "Xuất bản báo cáo dạng PDF/Web công khai và thiết lập lịch cập nhật dữ liệu ESG hàng quý."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 3 lớp của EcoVadis/FDI Audit: Chính sách (Policies - chiếm ~25%) + Hành động thực tế (Actions - chiếm ~40%) + Kết quả đo lường được (Results/KPIs - chiếm ~35%). Chỉ có văn bản chính sách suông sẽ bị điểm rất thấp.",
    "Tỷ lệ tần suất tai nạn lao động nghỉ việc (LTIFR) = (Số vụ tai nạn lao động gây nghỉ việc x 1.000.000) / Tổng số giờ làm việc thực tế.",
    "Cường độ phát thải = Tổng phát thải KNK Scope 1 + 2 (tCO2e) / Doanh thu (tỷ đồng) hoặc Tổng sản lượng sản phẩm (tấn)."
  ],
  "pitfalls": [
    "Viết báo cáo ESG như một tài liệu quảng cáo PR nhiều mỹ từ ('xanh', 'bền vững', 'tuyệt đối') nhưng không có số liệu định lượng cụ thể hoặc giấu nhẹm số liệu tiêu cực.",
    "Chính sách ban hành không có ngày hiệu lực, không có chữ ký lãnh đạo và không có bằng chứng đã phổ biến cho công nhân.",
    "Số liệu nhân sự hoặc điện nước trong Báo cáo ESG không khớp với Báo cáo tài chính hoặc Báo cáo quan trắc môi trường đã nộp cho nhà nước."
  ],
  "checklist": [
    "Ma trận Đánh giá trọng yếu (Materiality Matrix) và Bộ 15-20 chỉ số KPI E-S-G cho SME",
    "Bộ 04 Chính sách ESG cốt lõi (Môi trường, Lao động/Nhân quyền, Đạo đức, Chuỗi cung ứng)",
    "Đề cương và Mẫu Báo cáo ESG tinh gọn theo chuẩn GRI / VSME",
    "Checklist bằng chứng sẵn sàng nộp đánh giá EcoVadis / Sedex SMETA"
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
