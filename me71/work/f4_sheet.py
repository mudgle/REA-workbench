import csv

rows = [
    # order, map, cells, from, to, why, must_log
    [1, 'LDRXN', 'all 16 columns', '104-130 % (peak 130.3)', '150-160 % peak (181 only with K04/downpipes)',
     '181 % is beyond K03 capability; you pay in heat, not power', 'boost actual vs specified 3000-6000 rpm'],
    [1, 'LDRXNZK', 'all 16 columns', '104-130 %', 'same as LDRXN', 'knock-variant must match the main target',
     'knock retard while on boost'],
    [2, 'KFLDRL', 'column 9 (duty ceiling)', '77-99.8 %', '97-98 % ceiling',
     'leave PID authority to correct overshoot', 'wastegate duty, boost error'],
    [3, 'KFMIOP', 'high-load cells col 9-10, 4000-6000 rpm', '~88-90 %', '+3-5 %',
     'give the torque model headroom for the higher airflow', 'actual torque (mdind) vs model'],
    [4, 'KFMI_UM', 'all cells', 'stock', '+5 % on the same cells as KFMIOP',
     'keep plausibility monitoring consistent', 'no P1630/P1650-class faults'],
    [4, 'KFMPED_UM', 'all cells', 'stock', '+5 %', 'same reason as KFMI_UM', 'no torque-monitor faults'],
    [5, 'KFZW', 'high-load columns 4000-6500 rpm', 'stock 4-18 deg', 'stock, or -1..-2 deg on knocking cells',
     'never advance blind; only add timing if logs show zero retard', 'knock retard per cylinder, EGT'],
    [5, 'KFZW2', 'high-load columns', 'stock', 'same as KFZW', 'VVT-active variant must match', 'knock retard, EGT'],
    [6, 'LAMFA', 'high-load columns', 'stock (verify)', '0.90 -> 0.85 if not already',
     'protect pistons/valves at 1 bar+', 'lambda actual vs specified, EGT'],
    [7, 'KFDLULS', 'all cells', '250-1000 hPa', '+100 hPa on the threshold',
     'stop P0234 during spool transients', 'fault memory after a week'],
]

with open(r'C:\REA\me71\stage1_worksheet.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['priority', 'map', 'cells', 'current', 'proposed', 'why', 'must_log'])
    w.writerows(rows)
print('wrote stage1_worksheet.csv', len(rows), 'rows')
