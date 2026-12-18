<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-innovation-startup-nq198-cert.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-innovation-startup-nq198-cert'
)

$ErrorActionPreference = 'Stop'
$SkillId = '481'
$SkillSlug = 'ceo-innovation-startup-nq198-cert'
$RepoUrl = 'https://github.com/vbc-official/ceo-innovation-startup-nq198-cert.git'

$RequiredInputs = @(
    @{ Field = 'Hồ sơ pháp lý doanh nghiệp'; Detail = 'Giấy chứng nhận ĐKDN (kiểm tra thời gian thành lập, cơ cấu sở hữu, lĩnh vực kinh doanh).' },
    @{ Field = 'Tài liệu chứng minh yếu tố ĐMST'; Detail = 'Bằng sáng chế, giải pháp hữu ích, bản quyền phần mềm, sản phẩm công nghệ mới hoặc mô hình kinh doanh đột phá.' },
    @{ Field = 'Báo cáo tài chính & Chỉ số tăng trưởng'; Detail = 'Doanh thu, chi phí R&D, tốc độ tăng trưởng hoặc văn bản cam kết đầu tư từ quỹ ĐMST/nhà đầu tư.' },
    @{ Field = 'Đề án/Thuyết minh dự án khởi nghiệp ĐMST'; Detail = 'Mô tả bài toán thị trường, giải pháp công nghệ, tính mới, khả năng mở rộng (scalability) và tác động kinh tế - xã hội.' }
)
$Checklist = @(
    'Bảng tự đánh giá mức độ đáp ứng tiêu chí Startup ĐMST theo NQ 198/2025 & NĐ 80/2021.',
    'Bản Thuyết minh dự án khởi nghiệp ĐMST chuẩn hóa phục vụ thẩm định.',
    'Danh mục tài liệu chứng minh SHTT, R&D và hồ sơ năng lực đội ngũ.',
    'Kế hoạch hạch toán thuế và danh sách các ưu đãi áp dụng sau khi có văn bản xác nhận.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập hồ sơ xác nhận Doanh nghiệp khởi nghiệp ĐMST hưởng ưu đãi NQ 198/2025'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
