$ErrorActionPreference='Stop'
$asm=[System.Reflection.Assembly]::Load([IO.File]::ReadAllBytes('C:\REA\vagsuite_embedded.exe'))
$t=$asm.GetType('VAGSuite.EDC15PFileParser')
$pf=$t.GetMethods() | Where-Object { $_.Name -eq 'parseFile' } | Select-Object -First 1
$mPart=$t.GetMethods() | Where-Object { $_.Name -eq 'ExtractPartnumber' } | Select-Object -First 1
$mSw=$t.GetMethods() | Where-Object { $_.Name -eq 'ExtractSoftwareNumber' } | Select-Object -First 1
$out='C:\REA\deepseek\catalogue\edc15p_symbols.csv'
New-Item -ItemType Directory -Force (Split-Path $out) | Out-Null
$w=New-Object System.IO.StreamWriter($out,[System.Text.Encoding]::UTF8)
$w.WriteLine('file|part|sw|varname|category|subcategory|addr|len|xlen|ylen|xaddr|yaddr|descr|xdescr|ydescr|xunits|yunits')
$files=Get-ChildItem 'C:\REA\deepseek\dump' -File | Where-Object { $_.Length -eq 524288 }
$i=0; $ok=0; $fail=0; $namedTotal=0
$progress='C:\REA\deepseek\catalogue\progress.txt'
foreach($f in $files){
  $i++
  $p=[Activator]::CreateInstance($t)
  $data=[IO.File]::ReadAllBytes($f.FullName)
  try {
    $part=$mPart.Invoke($p,[object[]]@(,$data)); $sw=$mSw.Invoke($p,[object[]]@(,$data))
    $res=$pf.Invoke($p,[object[]]@($f.FullName,$null,$null))
    foreach($s in $res){
      $named = $s.Category -ne 'Unknown maps'
      if($named){ $namedTotal++ }
      $w.WriteLine(('{0}|{1}|{2}|{3}|{4}|{5}|{6}|{7}|{8}|{9}|{10}|{11}|{12}|{13}|{14}|{15}|{16}' -f `
        $f.Name,$part,$sw,($s.Varname -replace '\|','/'),($s.Category -replace '\|','/'),($s.Subcategory -replace '\|','/'),$s.Flash_start_address,$s.Length,$s.X_axis_length,$s.Y_axis_length,$s.X_axis_address,$s.Y_axis_address,($s.Description -replace '\|','/'),($s.X_axis_descr -replace '\|','/'),($s.Y_axis_descr -replace '\|','/'),($s.XaxisUnits -replace '\|','/'),($s.YaxisUnits -replace '\|','/')))
    }
    $ok++
  } catch { $fail++; $w.WriteLine(('{0}|ERROR|{1}' -f $f.Name,($_.Exception.Message -replace '\|','/'))) }
  if(($i % 25) -eq 0){ $w.Flush(); "{0}/{1} ok={2} fail={3} named={4}" -f $i,$files.Count,$ok,$fail,$namedTotal | Set-Content $progress }
}
$w.Close()
"done {0}/{1} ok={2} fail={3} named={4}" -f $i,$files.Count,$ok,$fail,$namedTotal | Set-Content $progress