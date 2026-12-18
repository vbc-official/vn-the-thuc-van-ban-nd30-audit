<#
.SYNOPSIS
PowerShell runner for standalone skill repository vn-the-thuc-van-ban-nd30-audit.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/vn-the-thuc-van-ban-nd30-audit'
)

$ErrorActionPreference = 'Stop'
$SkillId = '501'
$SkillSlug = 'vn-the-thuc-van-ban-nd30-audit'
$RepoUrl = 'https://github.com/vbc-official/vn-the-thuc-van-ban-nd30-audit.git'

$RequiredInputs = @(
    @{ Field = 'Loại văn bản'; Detail = 'Công văn, Quyết định, Tờ trình, Báo cáo, Thông báo, Biên bản hoặc Quy chế.' },
    @{ Field = 'Cơ quan/Tổ chức ban hành'; Detail = 'Tên cơ quan chủ quản (nếu có) và tên đầy đủ của cơ quan/doanh nghiệp ban hành.' },
    @{ Field = 'Nội dung dự thảo'; Detail = 'Toàn văn nội dung dự thảo, danh sách căn cứ pháp lý, bảng biểu (nếu có) và nơi nhận.' }
)
$Checklist = @(
    'Văn bản đạt chuẩn 100% thông số A4, lề, phông Times New Roman 13-14 và số trang ẩn trang 1',
    'Đầy đủ Quốc hiệu, Tiêu ngữ, Số/ký hiệu, Địa danh ngày tháng, Trích yếu, Nơi nhận kết thúc ./.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm tra và Chuẩn hóa Kỹ thuật Trình bày Văn bản Hành chính theo Nghị định 30/2020/NĐ-CP'
            Category = 'Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính'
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
