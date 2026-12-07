$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$out = Join-Path $root 'agent_diversity_research_presentation_final.pptx'
$previewDir = Join-Path $root 'final_slide_previews'
New-Item -ItemType Directory -Force -Path $previewDir | Out-Null

$ppt = New-Object -ComObject PowerPoint.Application
$ppt.Visible = -1
$ppt.WindowState = 2
$pres = $ppt.Presentations.Add()
$pres.PageSetup.SlideWidth = 960
$pres.PageSetup.SlideHeight = 540

function RGB([int]$r,[int]$g,[int]$b){ return $r + ($g -shl 8) + ($b -shl 16) }
$navy=RGB 18 33 58; $ink=RGB 28 42 59; $muted=RGB 94 110 126
$paper=RGB 247 248 244; $teal=RGB 0 151 145; $amber=RGB 231 160 63
$white=RGB 255 255 255; $line=RGB 220 226 229; $red=RGB 194 86 73

function Txt($s,[string]$text,[single]$x,[single]$y,[single]$w,[single]$h,[single]$size=20,[int]$color=0,[bool]$bold=$false,[string]$font='Aptos'){
  $sh=$s.Shapes.AddTextbox(1,$x,$y,$w,$h); $sh.TextFrame.MarginLeft=0; $sh.TextFrame.MarginRight=0; $sh.TextFrame.MarginTop=0; $sh.TextFrame.MarginBottom=0; $sh.TextFrame.WordWrap=-1; $sh.TextFrame.TextRange.Text=$text; $tr=$sh.TextFrame.TextRange; $tr.Font.Name=$font; $tr.Font.Size=$size; $tr.Font.Bold=([int]$bold); $tr.Font.Color.RGB=$color; $tr.ParagraphFormat.SpaceAfter=5; return $sh
}
function Base([string]$title,[string]$kicker='RESEARCH RESULTS'){
  $s=$pres.Slides.Add($pres.Slides.Count+1,12); $s.FollowMasterBackground=0; $s.Background.Fill.ForeColor.RGB=$paper
  $null=Txt $s $kicker.ToUpper() 48 28 600 22 10 $teal $true
  $null=Txt $s $title 48 58 865 55 30 $navy $true
  $null=Txt $s ('AGENT DIVERSITY STUDY  ·  '+$pres.Slides.Count) 48 510 850 16 9 $muted $false
  return $s
}
function Rect($s,[single]$x,[single]$y,[single]$w,[single]$h,[int]$color,[bool]$round=$false){$typ=1;if($round){$typ=5};$q=$s.Shapes.AddShape($typ,$x,$y,$w,$h);$q.Fill.ForeColor.RGB=$color;$q.Line.Visible=0;$null=$q}
function BarRow($s,[string]$label,[single]$pct,[string]$value,[single]$y,[int]$color=$teal,[single]$max=50){$null=Txt $s $label 65 $y 235 24 15 $ink $true;Rect $s 300 ($y+3) 420 15 $line;Rect $s 300 ($y+3) (420*$pct/$max) 15 $color;$null=Txt $s $value 738 ($y-2) 165 23 15 $ink $true}

# 1 Cover
$s=$pres.Slides.Add(1,12);$s.FollowMasterBackground=0;$s.Background.Fill.ForeColor.RGB=$navy
Rect $s 0 0 18 540 $teal
$null=Txt $s "WHEN DOES AGENT`nDIVERSITY HELP?" 72 105 770 125 38 $white $true
$null=Txt $s 'A 50-task comparison of roles, model assignments, and multi-agent workflows' 74 246 790 72 23 (RGB 202 216 227) $false
Rect $s 74 365 120 5 $amber
$null=Txt $s 'COMP 590H  ·  AI Engineering with Foundation Models  ·  Fall 2026' 74 395 820 30 15 $white $false
$null=Txt $s 'Final results · SWE-bench Verified and course evaluations' 74 444 800 24 12 (RGB 202 216 227) $false

# 2 Research question and observed limitation
$s=Base 'Research question' 'QUESTION'
$null=Txt $s 'Does diversity among AI agents improve coding-task success and reduce errors under a comparable token budget?' 65 143 790 110 27 $ink $true
Rect $s 65 285 5 120 $teal
$null=Txt $s 'Observed limitation' 90 286 310 25 17 $teal $true
$null=Txt $s 'In early coding runs, the agent sometimes missed repository-specific edge cases or failed to verify that a patch fixed the reported issue.' 90 322 750 82 20 $ink

# 3 Motivation and hypothesis
$s=Base 'Motivation and hypothesis' 'WHY DIVERSITY?'
$null=Txt $s 'Survey concept' 65 142 390 25 16 $teal $true
$null=Txt $s 'Section 5: collective multi-agent reasoning. Agents can contribute different perspectives, with roles assigned generally or for a task domain.' 65 178 390 145 19 $ink
$null=Txt $s 'Testable hypothesis' 505 142 370 25 16 $amber $true
$null=Txt $s 'Specialized roles and varied models will raise pass@1 and reduce shared failures under the same configured token ceiling.' 505 178 375 145 19 $ink
$null=Txt $s 'MetaGPT motivates structured roles and collaboration. This study tests those ideas in a different harness and benchmark.' 65 380 805 60 16 $muted

# 4 Experimental conditions
$s=Base 'Experimental conditions' 'DESIGN'
$conds=@(@('Single agent','One GPT-5.6 Luna agent'),@('Homogeneous pair','Same model and general role'),@('Role-diverse pair','GPT-5.6 Luna agents with different responsibilities'),@('Model-diverse pair','GPT-5.6 Luna + GPT-5.6 Terra'),@('Combined pair','Different roles and different models'),@('Four-role pipeline','Planner → implementer → tester → fixer'))
$yy=135;foreach($c in $conds){Rect $s 65 $yy 830 49 $white $true;Rect $s 65 $yy 6 49 $teal;$null=Txt $s $c[0] 86 ($yy+8) 230 30 16 $navy $true;$null=Txt $s $c[1] 330 ($yy+8) 530 33 15 $ink;$yy+=57}

# 5 Benchmarks and scoring
$s=Base 'Benchmarks and scoring' 'MEASUREMENT'
$null=Txt $s 'SWE-bench Verified' 65 142 360 28 20 $navy $true
$null=Txt $s '50 issue instances across 12 repositories. The same task list was used for each condition; tasks ran in Docker.' 65 180 370 100 17 $ink
$null=Txt $s 'Course evaluations' 505 142 360 28 20 $navy $true
$null=Txt $s 'Development: 8/8. Held-out: 19/21. These are single-agent baseline results; diversity conditions were not tested here.' 505 180 360 100 17 $ink
Rect $s 65 325 830 110 (RGB 231 242 239) $true
$null=Txt $s 'Success = all task-specific automated tests pass (binary 0/1). Agent process errors are tracked separately and count as unsuccessful trials.' 90 349 780 60 19 $ink $true

# 6 Protocol and budget
$s=Base 'Protocol and token budget' 'METHOD'
$items=@('50 SWE-bench Verified tasks per run; same benchmark and Docker evaluation procedure.','One attempt per task, no retries, one concurrent trial.','Multi-agent runs used a configured 50,000-token cap per task.','We recorded pass rate, task-level outcomes, runtime, token logs, and agent exceptions.')
$yy=145;foreach($a in $items){Rect $s 68 ($yy+4) 12 12 $teal $true;$null=Txt $s $a 100 $yy 770 48 19 $ink;$yy+=72}
Rect $s 65 430 830 55 (RGB 255 241 222) $true
$null=Txt $s 'A shared maximum does not guarantee equal realized token use. Logged token figures also differ in how completely they were captured.' 85 445 790 30 15 $red $true

# 7 Main matrix chart (original 5.6 matrix)
$s=Base 'Initial matrix: SWE-bench Verified' '50 TASKS · ORIGINAL MODEL MATRIX'
$null=Txt $s 'Pass rate by condition · Pair 0 in teal, Pair 1 in amber' 65 120 800 24 15 $muted
$matrix=@(@('Single agent',24,24),@('Homogeneous',34,32),@('Role diverse',36,32),@('Model diverse',36,38),@('Roles + models',28,34),@('Planner pipeline',26,28))
$yy=158;foreach($m in $matrix){$null=Txt $s $m[0] 65 $yy 205 25 15 $ink $true;Rect $s 275 ($yy+1) 450 12 $line;Rect $s 275 ($yy+1) (450*$m[1]/40) 12 $teal;$null=Txt $s "$($m[1])%" 735 ($yy-5) 65 22 14 $teal $true;Rect $s 275 ($yy+17) 450 8 (RGB 235 230 216);Rect $s 275 ($yy+17) (450*$m[2]/40) 8 $amber;$null=Txt $s "$($m[2])%" 810 ($yy+10) 65 20 12 $muted;$yy+=49}
$null=Txt $s 'Each bar is one 50-task run. The initial single-agent baseline scored 12/50 (24%).' 65 463 800 20 12 $muted

# 8 Interpretation of main matrix and token use
$s=Base 'Initial matrix: signal and token cost' 'RESULTS'
$null=Txt $s '+14 percentage points' 65 142 390 45 28 $teal $true
$null=Txt $s 'Model-diverse Pair 1 passed 19/50 (38%), versus 12/50 (24%) for its original single-agent baseline.' 65 195 385 90 18 $ink
$null=Txt $s 'Realized tokens' 505 142 350 45 25 $amber $true
$null=Txt $s 'Mean input + output tokens per task: about 20.7k for single-agent runs and 39.2k–42.6k for multi-agent matrix runs.' 505 195 370 90 18 $ink
Rect $s 65 330 830 105 (RGB 255 241 222) $true
$null=Txt $s 'Interpretation' 90 348 200 22 15 $red $true
$null=Txt $s 'The strongest early pair beat the baseline, but it used roughly twice as many tokens. This does not establish a success advantage at equal realized token spend.' 90 378 775 45 16 $ink

# 9 GPT-6 Luna follow-up scores
$s=Base 'GPT-6 Luna follow-up results' 'SWE-BENCH VERIFIED · 50 TASKS'
$null=Txt $s 'The single-agent baseline scored 20/50. No multi-agent run exceeded it; model-diverse Pair 1 tied it.' 65 116 820 28 15 $muted
$rows=@(@('Single agent baseline',40,'20/50 · 0 errors',$navy),@('Model-diverse Pair 0 · GPT-6 → GPT-5.6',38,'19/50 · 2 errors',$teal),@('Model-diverse Pair 1 · GPT-5.6 → GPT-6',40,'20/50 · 2 errors',$teal),@('Homogeneous 2-role · two runs',35,'18/50, 17/50 · 1, 2 errors',$amber),@('GPT-6 four-role · two runs',26,'15/50, 11/50 · 0, 2 errors',$red))
$yy=162;foreach($r in $rows){$null=Txt $s $r[0] 65 $yy 300 30 14 $ink $true;Rect $s 370 ($yy+3) 285 13 $line;Rect $s 370 ($yy+3) (285*$r[1]/50) 13 $r[3];$null=Txt $s $r[2] 675 ($yy-1) 230 28 14 $ink $true;$yy+=55}
$null=Txt $s 'Pair 1 used GPT-5.6 Luna as implementer and GPT-6 Luna as reviewer.' 65 447 820 24 14 $muted

# 10 Token spend / reported token counts
$s=Base 'GPT-6 Luna token use' 'AGENT-REPORTED LOG COUNTS'
$null=Txt $s 'Median last reported token count per task log; the configured cap was 50,000 tokens.' 65 112 820 23 14 $muted
$tokenRows=@(@('Single agent baseline',43.6,'43.6k · logs 34/50'),@('Model-diverse Pair 0',42.7,'42.7k · 48/50'),@('Model-diverse Pair 1',44.4,'44.4k · 48/50'),@('Homogeneous pair · run 1',43.1,'43.1k · 49/50'),@('Homogeneous pair · repeat 2',42.8,'42.8k · 48/50'),@('Four-role pipeline · run 1',45.4,'45.4k · 50/50'),@('Four-role pipeline · repeat 2',45.6,'45.6k · 48/50'))
$yy=148;foreach($r in $tokenRows){$null=Txt $s $r[0] 65 $yy 275 22 14 $ink $true;Rect $s 350 ($yy+3) 360 12 $line;Rect $s 350 ($yy+3) (360*$r[1]/50) 12 $teal;$null=Txt $s $r[2] 725 ($yy-2) 190 22 13 $ink $true;$yy+=39}
$null=Txt $s 'These are the final “reported tokens” counts in agent stdout, not cumulative API token totals or billing. The harness did not record authoritative API token/cost totals for these follow-ups; some task logs have no count.' 65 435 830 53 12 $red $false

# 11 Interpretation and limitations
$s=Base 'What the results support' 'INTERPRETATION'
$pts=@('The GPT-6 Luna baseline scored 40%. Pair 1 tied it; every other tested GPT-6 multi-agent run scored lower.','Across two four-role runs, the pipeline averaged 26% (26/100 tasks) and had two agent exceptions.','The original matrix multi-agent runs averaged about 39k–43k actual input + output tokens, versus about 21k for its single-agent baseline.','Only two runs per follow-up condition; one attempt per task does not estimate run-to-run uncertainty.','The 50-task set includes 15 previously evaluated tasks and 35 added tasks. Course evaluations have baseline results only.')
$yy=137;foreach($p in $pts){Rect $s 68 ($yy+5) 10 10 $amber $true;$null=Txt $s $p 98 $yy 790 48 16 $ink;$yy+=68}

# 12 Next steps
$s=Base 'Next steps' 'WHAT WOULD STRENGTHEN THE CLAIM?'
$steps=@('Compare solved-task overlap across baseline, pairs, and four-role workflows.','Repeat the strongest conditions across more seeds and task orders.','Run the diversity conditions on the course class evaluations.','Control realized token budgets and capture provider-reported input, output, cached tokens, cost, and runtime.')
$yy=151;$n=1;foreach($p in $steps){Rect $s 68 $yy 35 35 $teal $true;$null=Txt $s "$n" 80 ($yy+7) 22 20 14 $white $true;$null=Txt $s $p 125 ($yy+3) 750 48 17 $ink;$yy+=76;$n++}

# 13 References
$s=Base 'References and data sources' 'SOURCES'
$null=Txt $s 'Assigned survey' 65 136 230 25 16 $teal $true
$null=Txt $s 'Course survey, Section 5: “Collective Multi-Agent Reasoning.”' 65 169 820 30 17 $ink
$null=Txt $s 'Original study' 65 224 230 25 16 $teal $true
$null=Txt $s 'Hong, S. et al. (2023). “MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework.” ICLR 2024.' 65 257 820 54 16 $ink
$null=Txt $s 'https://openreview.net/pdf?id=VtmBAGCN7o' 65 302 820 25 14 $muted
$null=Txt $s 'Evaluation data' 65 355 230 25 16 $teal $true
$null=Txt $s 'Project records: expanded_50/results_all_conditions.csv; gpt6_luna_followup_results.md; run result.json and agent stdout logs.' 65 388 820 46 15 $ink
$null=Txt $s 'Benchmark: SWE-bench Verified. Course evaluation figures are from the project baseline records.' 65 449 820 30 13 $muted

$pres.SaveAs($out,24)
for($i=1;$i -le $pres.Slides.Count;$i++){ $path=Join-Path $previewDir ('slide-{0:D2}.png' -f $i); $pres.Slides.Item($i).Export($path,'PNG',1600,900) }
$slideCount=$pres.Slides.Count
$pres.Close();$ppt.Quit()
[pscustomobject]@{pptx=$out;slides=$slideCount;bytes=(Get-Item $out).Length;previews=$previewDir}|Format-List
