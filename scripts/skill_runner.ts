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
  "id": "481",
  "slug": "ceo-innovation-startup-nq198-cert",
  "title": "Lập hồ sơ xác nhận Doanh nghiệp khởi nghiệp ĐMST hưởng ưu đãi NQ 198/2025",
  "description": "Hướng dẫn rà soát điều kiện, chuẩn bị hồ sơ chứng minh yếu tố đổi mới sáng tạo và thực hiện thủ tục đề nghị xác nhận Doanh nghiệp khởi nghiệp sáng tạo (Startup ĐMST) để tiếp cận các chính sách ưu đãi thuế, mặt bằng và hỗ trợ theo Nghị quyết 198/2025/QH15.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Hồ sơ pháp lý doanh nghiệp",
      "detail": "Giấy chứng nhận ĐKDN (kiểm tra thời gian thành lập, cơ cấu sở hữu, lĩnh vực kinh doanh)."
    },
    {
      "field": "Tài liệu chứng minh yếu tố ĐMST",
      "detail": "Bằng sáng chế, giải pháp hữu ích, bản quyền phần mềm, sản phẩm công nghệ mới hoặc mô hình kinh doanh đột phá."
    },
    {
      "field": "Báo cáo tài chính & Chỉ số tăng trưởng",
      "detail": "Doanh thu, chi phí R&D, tốc độ tăng trưởng hoặc văn bản cam kết đầu tư từ quỹ ĐMST/nhà đầu tư."
    },
    {
      "field": "Đề án/Thuyết minh dự án khởi nghiệp ĐMST",
      "detail": "Mô tả bài toán thị trường, giải pháp công nghệ, tính mới, khả năng mở rộng (scalability) và tác động kinh tế - xã hội."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Đối chiếu điều kiện tiêu chuẩn Startup ĐMST theo quy định hiện hành",
      "actions": [
        "Kiểm tra thời gian hoạt động (thường không quá 05 năm kể từ ngày cấp ĐKDN lần đầu theo chuẩn DNNVV khởi nghiệp sáng tạo) và không thuộc trường hợp sáp nhập/chia tách biến tướng.",
        "Đánh giá căn cứ chứng minh tính đổi mới sáng tạo: sở hữu tài sản trí tuệ, sản phẩm mới chưa từng có trên thị trường, hoặc đã được quỹ đầu tư khởi nghiệp sáng tạo/tổ chức hỗ trợ ĐMST uy tín lựa chọn đầu tư."
      ]
    },
    {
      "stepTitle": "Hoàn thiện bộ hồ sơ chứng minh quyền sở hữu trí tuệ và R&D",
      "actions": [
        "Tập hợp Giấy chứng nhận đăng ký bản quyền tác giả phần mềm, đơn/bằng độc quyền sáng chế, giải pháp hữu ích hoặc hợp đồng chuyển giao công nghệ.",
        "Hạch toán tách bạch chi phí R&D, chi phí phát triển sản phẩm mới trên sổ sách kế toán để chứng minh tỷ trọng đầu tư cho ĐMST."
      ]
    },
    {
      "stepTitle": "Soạn thảo Thuyết minh dự án khởi nghiệp sáng tạo",
      "actions": [
        "Trình bày rõ 5 phần: Tính cấp thiết của vấn đề, Công nghệ/Mô hình kinh doanh lõi khác biệt, Bằng chứng thị trường (Traction/Pilot), Năng lực đội ngũ sáng lập và Kế hoạch sử dụng ưu đãi.",
        "Đảm bảo số liệu kỹ thuật và tài chính nhất quán tuyệt đối với báo cáo thuế và hồ sơ gọi vốn."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ đề nghị xác nhận tại cơ quan có thẩm quyền",
      "actions": [
        "Xác định đầu mối tiếp nhận tại địa phương (Sở Khoa học và Công nghệ hoặc Trung tâm Đổi mới sáng tạo / Ban quản lý khu công nghệ cao tùy cơ chế địa phương).",
        "Nộp hồ sơ trực tiếp hoặc qua Cổng dịch vụ công, chuẩn bị phiên giải trình trực tiếp trước Hội đồng thẩm định nếu được yêu cầu."
      ]
    },
    {
      "stepTitle": "Kích hoạt các gói ưu đãi sau khi được xác nhận",
      "actions": [
        "Làm việc với bộ phận kế toán - thuế để áp dụng đúng thời điểm các ưu đãi miễn, giảm thuế TNDN/TNCN (như miễn thuế cho thu nhập từ chuyển nhượng cổ phần, phần vốn góp vào doanh nghiệp khởi nghiệp ĐMST theo NQ 198/2025).",
        "Theo dõi nghĩa vụ báo cáo định kỳ và lưu giữ hồ sơ chứng minh điều kiện ưu đãi để phục vụ thanh tra, quyết toán thuế."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc chứng minh tính ĐMST: Phải gắn với tài sản trí tuệ hợp pháp hoặc sản phẩm/mô hình kinh doanh mới có khả năng tăng trưởng nhanh, không phải kinh doanh thương mại thuần túy.",
    "Quy tắc hạch toán riêng: Thu nhập và chi phí từ hoạt động khởi nghiệp ĐMST được hưởng ưu đãi thuế phải hạch toán riêng biệt với các hoạt động kinh doanh thông thường khác.",
    "Lưu ý hiệu lực văn bản hướng dẫn: Luôn đối chiếu Nghị định/Thông tư hướng dẫn thi hành mới nhất của NQ 198/2025/QH15 tại thời điểm nộp hồ sơ."
  ],
  "pitfalls": [
    "Chỉ sao chép ý tưởng kinh doanh truyền thống hoặc mở đại lý bán hàng nhưng lại nộp hồ sơ xin xác nhận Startup ĐMST.",
    "Không tách bạch chi phí và doanh thu ĐMST trên sổ sách kế toán, dẫn đến bị cơ quan thuế xuất toán khi quyết toán ưu đãi.",
    "Chưa đăng ký quyền sở hữu trí tuệ (bản quyền phần mềm, nhãn hiệu, sáng chế) đứng tên pháp nhân công ty mà vẫn đứng tên cá nhân founder."
  ],
  "checklist": [
    "Bảng tự đánh giá mức độ đáp ứng tiêu chí Startup ĐMST theo NQ 198/2025 & NĐ 80/2021.",
    "Bản Thuyết minh dự án khởi nghiệp ĐMST chuẩn hóa phục vụ thẩm định.",
    "Danh mục tài liệu chứng minh SHTT, R&D và hồ sơ năng lực đội ngũ.",
    "Kế hoạch hạch toán thuế và danh sách các ưu đãi áp dụng sau khi có văn bản xác nhận."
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
