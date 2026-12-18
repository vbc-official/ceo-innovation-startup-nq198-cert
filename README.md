# Lập hồ sơ xác nhận Doanh nghiệp khởi nghiệp ĐMST hưởng ưu đãi NQ 198/2025

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-innovation-startup-nq198-cert` | **Giấy phép:** MIT

Hướng dẫn rà soát điều kiện, chuẩn bị hồ sơ chứng minh yếu tố đổi mới sáng tạo và thực hiện thủ tục đề nghị xác nhận Doanh nghiệp khởi nghiệp sáng tạo (Startup ĐMST) để tiếp cận các chính sách ưu đãi thuế, mặt bằng và hỗ trợ theo Nghị quyết 198/2025/QH15.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập hồ sơ xác nhận Doanh nghiệp khởi nghiệp ĐMST hưởng ưu đãi NQ 198/2025** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Startup công nghệ hoặc doanh nghiệp có mô hình kinh doanh mới muốn tiếp cận các ưu đãi miễn, giảm thuế TNDN/TNCN và hỗ trợ từ Nghị quyết 198/2025/QH15.
- Doanh nghiệp chuẩn bị gọi vốn từ nhà đầu tư thiên thần hoặc quỹ đầu tư mạo hiểm và muốn tận dụng cơ chế ưu đãi thuế chuyển nhượng vốn.
- Cần chuẩn hóa hồ sơ năng lực ĐMST để xin vào khu công nghệ cao, trung tâm ĐMST hoặc tham gia các gói hỗ trợ từ Sở KH&CN.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-innovation-startup-nq198-cert` để thực hiện: Lập hồ sơ xác nhận Doanh nghiệp khởi nghiệp ĐMST hưởng ưu đãi NQ 198/2025."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập hồ sơ xác nhận Doanh nghiệp khởi nghiệp ĐMST hưởng ưu đãi NQ 198/2025."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập hồ sơ xác nhận Doanh nghiệp khởi nghiệp ĐMST hưởng ưu đãi NQ 198/2025."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị quyết số 198/2025/QH15 của Quốc hội về một số cơ chế, chính sách đặc biệt phát triển kinh tế tư nhân (bao gồm ưu đãi cho doanh nghiệp khởi nghiệp sáng tạo).
- Luật Hỗ trợ doanh nghiệp nhỏ và vừa 2017 và Nghị định 80/2021/NĐ-CP về tiêu chí xác định doanh nghiệp nhỏ và vừa khởi nghiệp sáng tạo.
- Các văn bản hướng dẫn của Bộ Khoa học và Công nghệ, Bộ Tài chính và UBND cấp tỉnh về trình tự xác nhận Startup ĐMST.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Hồ sơ pháp lý doanh nghiệp** | Giấy chứng nhận ĐKDN (kiểm tra thời gian thành lập, cơ cấu sở hữu, lĩnh vực kinh doanh). |
| **Tài liệu chứng minh yếu tố ĐMST** | Bằng sáng chế, giải pháp hữu ích, bản quyền phần mềm, sản phẩm công nghệ mới hoặc mô hình kinh doanh đột phá. |
| **Báo cáo tài chính & Chỉ số tăng trưởng** | Doanh thu, chi phí R&D, tốc độ tăng trưởng hoặc văn bản cam kết đầu tư từ quỹ ĐMST/nhà đầu tư. |
| **Đề án/Thuyết minh dự án khởi nghiệp ĐMST** | Mô tả bài toán thị trường, giải pháp công nghệ, tính mới, khả năng mở rộng (scalability) và tác động kinh tế - xã hội. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Hồ sơ pháp lý doanh nghiệp": "<Giấy chứng nhận ĐKDN (kiểm tra thời gian thành l>",
  "Tài liệu chứng minh yếu tố ĐMST": "<Bằng sáng chế, giải pháp hữu ích, bản quyền phần>",
  "Báo cáo tài chính & Chỉ số tăng trưởng": "<Doanh thu, chi phí R&D, tốc độ tăng trưởng hoặc >",
  "Đề án/Thuyết minh dự án khởi nghiệp ĐMST": "<Mô tả bài toán thị trường, giải pháp công nghệ, >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Đối chiếu điều kiện tiêu chuẩn Startup ĐMST theo quy định hiện hành
  - Kiểm tra thời gian hoạt động (thường không quá 05 năm kể từ ngày cấp ĐKDN lần đầu theo chuẩn DNNVV khởi nghiệp sáng tạo) và không thuộc trường hợp sáp nhập/chia tách biến tướng.
  - Đánh giá căn cứ chứng minh tính đổi mới sáng tạo: sở hữu tài sản trí tuệ, sản phẩm mới chưa từng có trên thị trường, hoặc đã được quỹ đầu tư khởi nghiệp sáng tạo/tổ chức hỗ trợ ĐMST uy tín lựa chọn đầu tư.

### Bước 2: Hoàn thiện bộ hồ sơ chứng minh quyền sở hữu trí tuệ và R&D
  - Tập hợp Giấy chứng nhận đăng ký bản quyền tác giả phần mềm, đơn/bằng độc quyền sáng chế, giải pháp hữu ích hoặc hợp đồng chuyển giao công nghệ.
  - Hạch toán tách bạch chi phí R&D, chi phí phát triển sản phẩm mới trên sổ sách kế toán để chứng minh tỷ trọng đầu tư cho ĐMST.

### Bước 3: Soạn thảo Thuyết minh dự án khởi nghiệp sáng tạo
  - Trình bày rõ 5 phần: Tính cấp thiết của vấn đề, Công nghệ/Mô hình kinh doanh lõi khác biệt, Bằng chứng thị trường (Traction/Pilot), Năng lực đội ngũ sáng lập và Kế hoạch sử dụng ưu đãi.
  - Đảm bảo số liệu kỹ thuật và tài chính nhất quán tuyệt đối với báo cáo thuế và hồ sơ gọi vốn.

### Bước 4: Nộp hồ sơ đề nghị xác nhận tại cơ quan có thẩm quyền
  - Xác định đầu mối tiếp nhận tại địa phương (Sở Khoa học và Công nghệ hoặc Trung tâm Đổi mới sáng tạo / Ban quản lý khu công nghệ cao tùy cơ chế địa phương).
  - Nộp hồ sơ trực tiếp hoặc qua Cổng dịch vụ công, chuẩn bị phiên giải trình trực tiếp trước Hội đồng thẩm định nếu được yêu cầu.

### Bước 5: Kích hoạt các gói ưu đãi sau khi được xác nhận
  - Làm việc với bộ phận kế toán - thuế để áp dụng đúng thời điểm các ưu đãi miễn, giảm thuế TNDN/TNCN (như miễn thuế cho thu nhập từ chuyển nhượng cổ phần, phần vốn góp vào doanh nghiệp khởi nghiệp ĐMST theo NQ 198/2025).
  - Theo dõi nghĩa vụ báo cáo định kỳ và lưu giữ hồ sơ chứng minh điều kiện ưu đãi để phục vụ thanh tra, quyết toán thuế.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc chứng minh tính ĐMST: Phải gắn với tài sản trí tuệ hợp pháp hoặc sản phẩm/mô hình kinh doanh mới có khả năng tăng trưởng nhanh, không phải kinh doanh thương mại thuần túy.
- Quy tắc hạch toán riêng: Thu nhập và chi phí từ hoạt động khởi nghiệp ĐMST được hưởng ưu đãi thuế phải hạch toán riêng biệt với các hoạt động kinh doanh thông thường khác.
- Lưu ý hiệu lực văn bản hướng dẫn: Luôn đối chiếu Nghị định/Thông tư hướng dẫn thi hành mới nhất của NQ 198/2025/QH15 tại thời điểm nộp hồ sơ.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉ sao chép ý tưởng kinh doanh truyền thống hoặc mở đại lý bán hàng nhưng lại nộp hồ sơ xin xác nhận Startup ĐMST.
- [!] Không tách bạch chi phí và doanh thu ĐMST trên sổ sách kế toán, dẫn đến bị cơ quan thuế xuất toán khi quyết toán ưu đãi.
- [!] Chưa đăng ký quyền sở hữu trí tuệ (bản quyền phần mềm, nhãn hiệu, sáng chế) đứng tên pháp nhân công ty mà vẫn đứng tên cá nhân founder.

### Checklist đầu ra bắt buộc
- [ ] Bảng tự đánh giá mức độ đáp ứng tiêu chí Startup ĐMST theo NQ 198/2025 & NĐ 80/2021.
- [ ] Bản Thuyết minh dự án khởi nghiệp ĐMST chuẩn hóa phục vụ thẩm định.
- [ ] Danh mục tài liệu chứng minh SHTT, R&D và hồ sơ năng lực đội ngũ.
- [ ] Kế hoạch hạch toán thuế và danh sách các ưu đãi áp dụng sau khi có văn bản xác nhận.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-innovation-startup-nq198-cert.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-innovation-startup-nq198-cert` (Windows) hoặc `~/.gemini/config/plugins/ceo-innovation-startup-nq198-cert` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-innovation-startup-nq198-cert/` vào `.agents/skills/ceo-innovation-startup-nq198-cert` hoặc `.claude/skills/ceo-innovation-startup-nq198-cert`.

### Cấu trúc tệp trong Repository
```text
ceo-innovation-startup-nq198-cert/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-innovation-startup-nq198-cert/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
