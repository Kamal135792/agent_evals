$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$configDir = Join-Path $root 'gpt6_200k_configs'
New-Item -ItemType Directory -Force -Path $configDir | Out-Null
$jobsDir = 'experiments/agent_diversity/expanded_50/gpt6_200k_jobs'
$cap = '200000'

function Read-Config([string]$name) {
    $path = Join-Path $root $name
    return Get-Content -LiteralPath $path -Raw | ConvertFrom-Json
}

function Write-Run($config, [string]$name, [string]$jobName, [string]$condition, [string]$pair, [string]$modelA, [string]$modelB, [string]$modelName, [string]$agentName) {
    $config.job_name = $jobName
    $config.jobs_dir = $jobsDir
    $config.n_concurrent_trials = 2
    $agent = $config.agents[0]
    $agent.model_name = $modelName
    $agent.kwargs.agent = $agentName
    if ($null -eq $agent.env) { Add-Member -InputObject $agent -MemberType NoteProperty -Name env -Value ([pscustomobject]@{}) -Force }
    Add-Member -InputObject $agent.env -MemberType NoteProperty -Name 'AGENTS590_MAX_TOTAL_TOKENS' -Value $cap -Force
    if ($agentName -eq 'diversity_agent') {
        Add-Member -InputObject $agent.env -MemberType NoteProperty -Name 'AGENTS590_DIVERSITY_CONDITION' -Value $condition -Force
        Add-Member -InputObject $agent.env -MemberType NoteProperty -Name 'AGENTS590_DIVERSITY_PAIR' -Value $pair -Force
        Add-Member -InputObject $agent.env -MemberType NoteProperty -Name 'AGENTS590_MODEL_A' -Value $modelA -Force
        Add-Member -InputObject $agent.env -MemberType NoteProperty -Name 'AGENTS590_MODEL_B' -Value $modelB -Force
        Add-Member -InputObject $agent.env -MemberType NoteProperty -Name 'AGENTS590_ROLE_PROFILE' -Value 'implementer_reviewer' -Force
    }
    $path = Join-Path $configDir $name
    $json = $config | ConvertTo-Json -Depth 100
    [System.IO.File]::WriteAllText($path, $json, (New-Object System.Text.UTF8Encoding($false)))
}

$g6 = 'openai/gpt-6-luna'
$g56 = 'openai/gpt-5.6-luna'

$baseline = Read-Config 'gpt6_luna_configs/baseline.json'
Write-Run $baseline '01_gpt6_single_baseline.json' 'gpt6-200k-single-baseline-r1' '' '' $g6 $g6 $g6 'kamalv_agent'

$homogeneous = Read-Config 'gpt6_luna_configs/g6_luna_role_pair_50.json'
Write-Run $homogeneous '02_gpt6_homogeneous_identical.json' 'gpt6-200k-homogeneous-identical-r1' 'homogeneous' '0' $g6 $g6 $g6 'diversity_agent'

$model0 = Read-Config 'gpt6_luna_configs/pair0.json'
Write-Run $model0 '03_model_diverse_gpt6_to_gpt56.json' 'gpt6-200k-model-diverse-gpt6-to-gpt56-r1' 'model_diverse' '0' $g6 $g56 $g6 'diversity_agent'

$model1 = Read-Config 'gpt6_luna_configs/pair1.json'
Write-Run $model1 '04_model_diverse_gpt56_to_gpt6.json' 'gpt6-200k-model-diverse-gpt56-to-gpt6-r1' 'model_diverse' '1' $g6 $g56 $g56 'diversity_agent'

$roles = Read-Config 'gpt6_luna_configs/g6_luna_role_pair_50.json'
Write-Run $roles '05_gpt6_role_diverse_implementer_reviewer.json' 'gpt6-200k-role-diverse-implementer-reviewer-r1' 'role_diverse' '0' $g6 $g6 $g6 'diversity_agent'

$pipeline = Read-Config 'gpt6_luna_configs/g6_luna_four_role_pipeline_50.json'
Write-Run $pipeline '06_gpt6_four_role_pipeline.json' 'gpt6-200k-four-role-pipeline-r1' 'planner_pipeline' '0' $g6 $g6 $g6 'diversity_agent'

$combined0 = Read-Config 'configs/combined_pair0.json'
Write-Run $combined0 '07_combined_gpt6_to_gpt56.json' 'gpt6-200k-combined-gpt6-to-gpt56-r1' 'combined' '0' $g6 $g56 $g6 'diversity_agent'

$combined1 = Read-Config 'configs/combined_pair1.json'
Write-Run $combined1 '08_combined_gpt56_to_gpt6.json' 'gpt6-200k-combined-gpt56-to-gpt6-r1' 'combined' '1' $g6 $g56 $g56 'diversity_agent'

Get-ChildItem -LiteralPath $configDir -Filter '*.json' | Sort-Object Name | ForEach-Object {
    $cfg = Get-Content -LiteralPath $_.FullName -Raw | ConvertFrom-Json
    [pscustomobject]@{File=$_.Name; Job=$cfg.job_name; Tasks=$cfg.datasets[0].task_names.Count; Concurrent=$cfg.n_concurrent_trials; Cap=$cfg.agents[0].env.AGENTS590_MAX_TOTAL_TOKENS}
} | Format-Table -AutoSize
