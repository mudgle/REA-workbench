param([string]$Folder="C:\REA\deepseek\dump",[string]$Out="C:\REA\parity_vs.csv")
$ErrorActionPreference='Stop'
$asm=[System.Reflection.Assembly]::Load([IO.File]::ReadAllBytes('C:\REA\vagsuite_embedded.exe'))
$t=$asm.GetType('VAGSuite.EDC15P_checksum')
$m41=$t.GetMethods() | ? { $_.Name -eq 'tdi41_checksum_search' } | Select-Object -First 1
$mv2=$t.GetMethods() | ? { $_.Name -eq 'tdi41v2_checksum_search' } | Select-Object -First 1
$m02=$t.GetMethods() | ? { $_.Name -eq 'tdi41_2002_checksum_search' } | Select-Object -First 1
$w=New-Object System.IO.StreamWriter($Out,[System.Text.Encoding]::UTF8)
$w.WriteLine('file|tag|method|result|found|match|incorrect')
$files=Get-ChildItem $Folder -File | Where-Object { $_.Length -eq 524288 }
$n=0
foreach($f in $files){
  $n++
  try {
    $b=[IO.File]::ReadAllBytes($f.FullName)
    $tag=[int]$b[0x13FFA] + 256*[int]$b[0x13FFB]
    $meth = if($tag -eq 0xE124){'v2'} elseif($tag -eq 0xE094 -or $tag -eq 0xE441){'v41'} else {'2002'}
    $m = if($meth -eq 'v2'){$mv2} elseif($meth -eq 'v41'){$m41} else {$m02}
    $p=[Activator]::CreateInstance($t)
    $r=$m.Invoke($p,[object[]]@($b,[uint32]0,$false))
    $w.WriteLine(('{0}|{1}|{2}|{3}|{4}|{5}|{6}' -f $f.Name,('0x{0:X4}' -f $tag),$meth,$r,$p.ChecksumsFound,$p.ChecksumsMatch,$p.ChecksumsIncorrect))
  } catch {
    $w.WriteLine(('{0}||error|{1}|0|0|0' -f $f.Name,($_.Exception.Message -replace '\|','/')))
  }
  if(($n % 100) -eq 0){ $w.Flush() }
}
$w.Close()
"done $n files -> $Out"