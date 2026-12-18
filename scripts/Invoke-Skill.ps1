<#
.SYNOPSIS
PowerShell runner for standalone skill repository agr-esg-report-sme-supplychain.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/agr-esg-report-sme-supplychain'
)

$ErrorActionPreference = 'Stop'
$SkillId = '391'
$SkillSlug = 'agr-esg-report-sme-supplychain'
$RepoUrl = 'https://github.com/vbc-official/agr-esg-report-sme-supplychain.git'

$RequiredInputs = @(
    @{ Field = 'Ngành nghề & khách hàng FDI'; Detail = 'Lĩnh vực hoạt động, quy mô nhân sự/doanh thu và yêu cầu cụ thể từ khách hàng (GRI, EcoVadis hay bảng câu hỏi riêng).' },
    @{ Field = 'Số liệu Môi trường (E)'; Detail = 'Tiêu thụ điện, nước, nhiên liệu, lượng rác thải sinh hoạt/nguy hại, nước thải và các sáng kiến tiết kiệm năng lượng.' },
    @{ Field = 'Số liệu Xã hội (S)'; Detail = 'Cơ cấu nhân sự (nam/nữ), tỷ lệ tham gia BHXH, số giờ đào tạo bình quân, số vụ tai nạn lao động, chính sách phúc lợi.' },
    @{ Field = 'Tài liệu Quản trị (G)'; Detail = 'Bộ quy tắc ứng xử (Code of Conduct), chính sách chống hối lộ/tham nhũng, kênh tiếp nhận khiếu nại và bảo mật dữ liệu.' }
)
$Checklist = @(
    'Ma trận Đánh giá trọng yếu (Materiality Matrix) và Bộ 15-20 chỉ số KPI E-S-G cho SME',
    'Bộ 04 Chính sách ESG cốt lõi (Môi trường, Lao động/Nhân quyền, Đạo đức, Chuỗi cung ứng)',
    'Đề cương và Mẫu Báo cáo ESG tinh gọn theo chuẩn GRI / VSME',
    'Checklist bằng chứng sẵn sàng nộp đánh giá EcoVadis / Sedex SMETA'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập Báo cáo phát triển bền vững (ESG) cho doanh nghiệp SME chuỗi FDI'
            Category = 'Nông nghiệp, OCOP, HTX & ESG Xanh'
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
