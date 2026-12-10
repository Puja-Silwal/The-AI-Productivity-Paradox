param([string]$Root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.IO.Compression.FileSystem
Add-Type -AssemblyName System.Windows.Forms.DataVisualization
$outDir=Join-Path $Root 'outputs/charts/paper_restored'
New-Item -ItemType Directory -Force -Path $outDir | Out-Null
$pw=Import-Csv (Join-Path $Root 'data/processed/PwC_UK_2026_Validated_v2.csv')
$bist=Import-Csv (Join-Path $Root 'data/processed/BIST_2026_Validated.csv')
$head=Import-Csv (Join-Path $Root 'outputs/tables/ONS_headcount_by_operations.csv')
$training=Import-Csv (Join-Path $Root 'outputs/tables/ONS_training_by_barrier.csv')

function Compose-Chart([string]$FileName,[string]$Title,[string]$ChartType,[string[]]$Categories,[object[]]$SeriesData,[string]$AxisTitle,[string]$SourceNote,[double]$MaxValue=100) {
  $w=2100;$h=1360;$canvas=[Drawing.Bitmap]::new($w,$h);$g=[Drawing.Graphics]::FromImage($canvas);$g.Clear([Drawing.Color]::White);$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
  $navy=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(25,55,82));$ink=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(35,45,55));$blue=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(47,117,181));$orange=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(237,125,49));$green=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(112,173,71));$grid=[Drawing.Pen]::new([Drawing.Color]::FromArgb(225,230,235),2)
  $titleFont=[Drawing.Font]::new('Arial',28,[Drawing.FontStyle]::Bold);$labelFont=[Drawing.Font]::new('Arial',19);$smallFont=[Drawing.Font]::new('Arial',16);$valueFont=[Drawing.Font]::new('Arial',17,[Drawing.FontStyle]::Bold);$fmt=[Drawing.StringFormat]::new();$fmt.Trimming=[Drawing.StringTrimming]::EllipsisCharacter
  $g.DrawString($Title,$titleFont,$navy,[Drawing.RectangleF]::new(45,28,$w-90,56))
  $left=780;$right=1950;$top=150;$bottom=1040;$plotW=$right-$left;$n=$Categories.Count;$groupH=($bottom-$top)/$n;$colors=@($blue,$orange,$green)
  for($tick=0;$tick -le $MaxValue;$tick+=[math]::Max(10,[math]::Ceiling($MaxValue/5/10)*10)){$x=$left+($tick/$MaxValue)*$plotW;$g.DrawLine($grid,[single]$x,[single]$top,[single]$x,[single]$bottom);$g.DrawString("$tick",$labelFont,$ink,[single]($x-18),[single]($bottom+12))}
  $g.DrawString($AxisTitle,$labelFont,$ink,[Drawing.RectangleF]::new($left,$bottom+45,$plotW,34),[Drawing.StringFormat]::GenericDefault)
  for($i=0;$i -lt $n;$i++){$y=$top+$i*$groupH;$catRect=[Drawing.RectangleF]::new(40,[single]($y+8),[single]($left-60),[single]($groupH-12));$g.DrawString($Categories[$i],$labelFont,$ink,$catRect,$fmt);$barH=[math]::Min(40,($groupH-18)/$SeriesData.Count);for($si=0;$si -lt $SeriesData.Count;$si++){$v=[double]$SeriesData[$si].Values[$i];$by=$y+8+$si*($barH+5);$bw=($v/$MaxValue)*$plotW;$g.FillRectangle($colors[$si%3],[single]$left,[single]$by,[single]$bw,[single]$barH);$g.DrawString(("{0:0.0}%" -f $v),$valueFont,$ink,[single]($left+$bw+9),[single]($by+2))}}
  $legendY=1110;for($si=0;$si -lt $SeriesData.Count;$si++){$lx=65+$si*550;$g.FillRectangle($colors[$si%3],[single]$lx,[single]$legendY,28,24);$g.DrawString($SeriesData[$si].Name,$smallFont,$ink,[single]($lx+40),[single]($legendY-2))}
  $noteFont=[Drawing.Font]::new('Arial',15);$noteRect=[Drawing.RectangleF]::new(45,1170,$w-90,160);$g.DrawString($SourceNote,$noteFont,$ink,$noteRect,$fmt)
  $path=Join-Path $outDir $FileName;$canvas.Save($path,[Drawing.Imaging.ImageFormat]::Png);$fmt.Dispose();$grid.Dispose();$navy.Dispose();$ink.Dispose();$blue.Dispose();$orange.Dispose();$green.Dispose();$titleFont.Dispose();$labelFont.Dispose();$smallFont.Dispose();$valueFont.Dispose();$noteFont.Dispose();$g.Dispose();$canvas.Dispose();return $path
}

# Figure 3: same PWC06/PWC08 filter as notebook cell 37 (two published items).
$rows=@($pw|Where-Object metric_id -in @('PWC06','PWC08'))
if($rows.Count -ne 2){throw 'Expected exactly PWC06 and PWC08 in the validated PwC v2 file.'};$cats=@($rows|ForEach-Object measure);$vals=@($rows|ForEach-Object {[double]$_.value})
$pwc3=Compose-Chart 'R03_PwC_quality_and_employer_value.png' 'Figure 3 - PwC work quality and value experience' 'Bar' $cats @(@{Name='Reported share';Values=$vals}) 'Reported share (%)' 'Source: PwC UK Hopes and Fears 2026; PWC06 and PWC08. UK workers using AI; item-level technical denominators are not stated in the accessible release. Descriptive perceptions only; this does not measure employer productivity or value sharing.'

# Figure 4: exact PWC07/PWC09/PWC10/PWC20 cell-38 filter. PWC20 has a distinct population.
$rows=@($pw|Where-Object metric_id -in @('PWC07','PWC09','PWC10','PWC20')|Sort-Object @{Expression={@{'PWC07'=1;'PWC09'=2;'PWC10'=3;'PWC20'=4}[$_.metric_id]}})
if($rows.Count -ne 4){throw 'Expected exactly PWC07/PWC09/PWC10/PWC20 in the validated PwC v2 file.'};$cats=@($rows|ForEach-Object measure);$vals=@($rows|ForEach-Object {[double]$_.value})
$pwc4=Compose-Chart 'R04_PwC_work_conditions.png' 'Figure 4 - Reported skills, workload and work conditions' 'Bar' $cats @(@{Name='Reported share';Values=$vals}) 'Reported share (%)' 'Source: PwC UK Hopes and Fears 2026; PWC07, PWC09, PWC10 and PWC20. PWC07/09/10 refer to UK workers using AI; PWC20 refers to UK workers. Item-level technical denominators are not stated; do not treat these as a common-denominator comparison or causal effects.'

# Figure 6: same BIST metric filter as notebook cell 39.
$rows=@($bist|Where-Object metric_id -in @('BIST26_SKILLS_LIMITATION','BIST26_BIAS_ACCURACY'))
if($rows.Count -ne 2){throw 'Expected both BIST constraint metrics in the validated BIST file.'};$cats=@($rows|ForEach-Object question_or_measure);$vals=@($rows|ForEach-Object {[double]$_.value})
$bist6=Compose-Chart 'R06_BIST_skills_and_accuracy_constraints.png' 'Figure 6 - BIST skills and accuracy constraints' 'Bar' $cats @(@{Name='Reported share';Values=$vals}) 'Reported share (%)' 'Source: DSIT BIST 2026 Tables; AI-using respondents; weighted item estimates. Question-specific bases are not fully reported in this project file and may differ. These are reported constraints/concerns, not observed error rates or proof of governance failure.'

# Figure 7: published ONS conditional headcount outcomes; separate purpose groups.
$categories=@($head|ForEach-Object headcount_outcome);$s1=@($head|ForEach-Object {[double]$_.uses_ai_to_improve_operations});$s2=@($head|ForEach-Object {[double]$_.other_purposes_only})
$head7=Compose-Chart 'R07_ONS_conditional_headcount.png' 'Figure 7 - Conditional headcount reports by AI purpose' 'Column' $categories @(@{Name='Uses AI to improve operations';Values=$s1},@{Name='Other AI purposes only';Values=$s2}) 'Valid responses (%)' 'Source: ONS Figure 8, June 2026. Businesses reporting AI use; conditional valid responses, with not-sure/not-applicable responses excluded by source. Purpose-group bases differ. Descriptive association only; this does not show that AI caused employment changes.' 70

# Figure 8: ONS Figure 11 subgroup percentages; preserve subgroup comparison.
$categories=@($training|ForEach-Object approach);$s1=@($training|ForEach-Object {[double]$_.lack_of_expertise_barrier});$s2=@($training|ForEach-Object {[double]$_.no_barriers})
$train8=Compose-Chart 'R08_ONS_training_by_expertise_barrier.png' 'Figure 8 - Training responses by expertise barrier' 'Bar' $categories @(@{Name='Lack of expertise barrier';Values=$s1},@{Name='No barriers';Values=$s2}) 'Businesses reporting approach (%)' 'Source: ONS Figure 11, June 2026. Businesses with 10+ employees; subgroup denominators differ and responses are multiple-response. This descriptive subgroup comparison is not a causal training effect.' 70

@($pwc3,$pwc4,$bist6,$head7,$train8)|ForEach-Object{[pscustomobject]@{File=$_.Substring($Root.Length+1).Replace('\','/');Bytes=(Get-Item $_).Length;SHA256=(Get-FileHash $_ -Algorithm SHA256).Hash}}|Format-Table -AutoSize

