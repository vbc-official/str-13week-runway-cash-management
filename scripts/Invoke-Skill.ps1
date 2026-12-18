<#
.SYNOPSIS
PowerShell runner for standalone skill repository str-13week-runway-cash-management.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/str-13week-runway-cash-management'
)

$ErrorActionPreference = 'Stop'
$SkillId = '378'
$SkillSlug = 'str-13week-runway-cash-management'
$RepoUrl = 'https://github.com/vbc-official/str-13week-runway-cash-management.git'

$RequiredInputs = @(
    @{ Field = 'Opening Bank Balances'; Detail = 'Cleared cash across all operating, payroll, and reserve bank accounts.' },
    @{ Field = 'AR Aging & Expected Collections'; Detail = 'Open customer invoices with realistic expected collection weeks.' },
    @{ Field = 'Payroll & Tax Schedule'; Detail = 'Bi-weekly or semi-monthly gross payroll, benefits, and payroll tax draft dates.' },
    @{ Field = 'AP & Committed Spend'; Detail = 'Scheduled vendor bills, SaaS renewals, rent, debt repayments, and planned hires.' }
)
$Checklist = @(
    'Rolling 13-week direct cash flow model (base case and downside stress case)',
    'Minimum cash buffer and zero-cash-date alert threshold',
    'Weekly variance reconciliation log (Forecast vs Bank Actuals)',
    'Action list of deferrable outflows and accelerated collection targets'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Building a Rolling 13-Week Cash Flow and Runway Forecast'
            Category = 'Startup, SaaS & Business Finance'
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
