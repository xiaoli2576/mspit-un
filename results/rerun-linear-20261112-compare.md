# Old times come from a different session and are indicative only.

Sources: C:\Users\23857\VScode\MSPITUN\code\results\edge-bench-20261017.json, C:\Users\23857\VScode\MSPITUN\code\results\mc-bench-20261017.json

Objective checks (counts are timing cells; T1 avg/min/max share optima):

- T1: same-session pairs-vs-linear; 18 timing cells.
- mc: stored-value equality; 12 timing cells.
- structured / Path: same-session pairs-vs-linear; 5 timing cells.
- structured / Comb: same-session pairs-vs-linear; 5 timing cells.
- structured / Layered 4-ary: same-session pairs-vs-linear; 5 timing cells.
- edge: stored-value equality; 16 timing cells.
- controlled-mc: stored-value equality; 336 timing cells.

Post-pass optima: C:\Users\23857\VScode\MSPITUN\code\results\rerun-linear-20261112-optima.json
The post-pass runs in this process after both bench subprocesses exit; it does not change timed work.

Ratio = old / new (greater than 1 means faster).

| Cell | Old seconds | New seconds | Old/new |
|---|---:|---:|---:|
| ('T1', 50, 15, 'avg') | 0.000468859996 | 0.000196340002 | 2.388 |
| ('T1', 50, 15, 'max') | 0.000518000001 | 0.000227700002 | 2.27492 |
| ('T1', 50, 15, 'min') | 0.000446399994 | 0.000182000003 | 2.45275 |
| ('T1', 100, 30, 'avg') | 0.000871559998 | 0.000428139998 | 2.03569 |
| ('T1', 100, 30, 'max') | 0.0011331 | 0.000504099997 | 2.24777 |
| ('T1', 100, 30, 'min') | 0.000593600009 | 0.000396899995 | 1.49559 |
| ('T1', 200, 60, 'avg') | 0.00253979999 | 0.000911859999 | 2.7853 |
| ('T1', 200, 60, 'max') | 0.00274 | 0.0010242 | 2.67526 |
| ('T1', 200, 60, 'min') | 0.00192459999 | 0.000866499991 | 2.22112 |
| ('T1', 500, 150, 'avg') | 0.00726466 | 0.00264914 | 2.74227 |
| ('T1', 500, 150, 'max') | 0.0101261 | 0.00298999999 | 3.38666 |
| ('T1', 500, 150, 'min') | 0.0053588 | 0.0023273 | 2.30258 |
| ('T1', 1000, 300, 'avg') | 0.02592412 | 0.00526166 | 4.92699 |
| ('T1', 1000, 300, 'max') | 0.0313327 | 0.0054924 | 5.70474 |
| ('T1', 1000, 300, 'min') | 0.0197511 | 0.0049243 | 4.01095 |
| ('T1', 2000, 600, 'avg') | 0.0827552 | 0.01387422 | 5.96467 |
| ('T1', 2000, 600, 'max') | 0.0965199 | 0.0149353 | 6.46254 |
| ('T1', 2000, 600, 'min') | 0.0708791 | 0.0133442 | 5.3116 |
| ('edge', 'Comb', 1000, 10, 'alg1') | 0.00890879999 | 0.0053906 | 1.65265 |
| ('edge', 'Comb', 1000, 10, 'lei') | 0.0047877 | 0.00284450001 | 1.68314 |
| ('edge', 'Comb', 1000, 30, 'alg1') | 0.0191034 | 0.0115718 | 1.65086 |
| ('edge', 'Comb', 1000, 30, 'lei') | 0.0231561 | 0.0119825 | 1.93249 |
| ('edge', 'Comb', 1000, 100, 'alg1') | 0.0579982 | 0.0316856 | 1.83043 |
| ('edge', 'Comb', 1000, 100, 'lei') | 0.1848041 | 0.1100729 | 1.67892 |
| ('edge', 'Comb', 1000, 300, 'alg1') | 0.170211 | 0.0784937 | 2.16847 |
| ('edge', 'Comb', 1000, 300, 'lei') | 1.7507371 | 0.8331025 | 2.10147 |
| ('edge', 'Random', 1000, 10, 'alg1') | 0.00821969999 | 0.0048032 | 1.7113 |
| ('edge', 'Random', 1000, 10, 'lei') | 0.0056572 | 0.0032547 | 1.73816 |
| ('edge', 'Random', 1000, 30, 'alg1') | 0.0145122 | 0.0063485 | 2.28593 |
| ('edge', 'Random', 1000, 30, 'lei') | 0.0228373 | 0.0143661 | 1.58967 |
| ('edge', 'Random', 1000, 100, 'alg1') | 0.0348186 | 0.0082828 | 4.20372 |
| ('edge', 'Random', 1000, 100, 'lei') | 0.2029917 | 0.1052377 | 1.92889 |
| ('edge', 'Random', 1000, 300, 'alg1') | 0.068445 | 0.0120324 | 5.68839 |
| ('edge', 'Random', 1000, 300, 'lei') | 1.6750456 | 0.8669803 | 1.93205 |
| ('mc', 50, 'doubling') | 0.000373400001 | 0.000270433341 | 1.38075 |
| ('mc', 50, 'oneshot') | 0.000376666668 | 0.000283566662 | 1.32832 |
| ('mc', 100, 'doubling') | 0.000541233327 | 0.000402166659 | 1.34579 |
| ('mc', 100, 'oneshot') | 0.00079996667 | 0.000548966666 | 1.45722 |
| ('mc', 200, 'doubling') | 0.0013302 | 0.00091896667 | 1.4475 |
| ('mc', 200, 'oneshot') | 0.0021409 | 0.00141013334 | 1.51823 |
| ('mc', 500, 'doubling') | 0.00384663333 | 0.00213760001 | 1.79951 |
| ('mc', 500, 'oneshot') | 0.00978576666 | 0.00380176667 | 2.57401 |
| ('mc', 1000, 'doubling') | 0.0120399667 | 0.0049795 | 2.41791 |
| ('mc', 1000, 'oneshot') | 0.0325338333 | 0.00826856667 | 3.93464 |
| ('mc', 2000, 'doubling') | 0.0282758667 | 0.0117629 | 2.40382 |
| ('mc', 2000, 'oneshot') | 0.112227633 | 0.0187883333 | 5.97326 |
| ('structured', 'Comb', 100) | 0.00095300001 | 0.0006765 | 1.40872 |
| ('structured', 'Comb', 200) | 0.0035914 | 0.002227 | 1.61266 |
| ('structured', 'Comb', 500) | 0.015289 | 0.0122018 | 1.25301 |
| ('structured', 'Comb', 1000) | 0.0686076 | 0.0510254 | 1.34458 |
| ('structured', 'Comb', 2000) | 0.2695251 | 0.2150198 | 1.25349 |
| ('structured', 'Layered 4-ary', 100) | 0.000511500009 | 0.000323500004 | 1.58114 |
| ('structured', 'Layered 4-ary', 200) | 0.0011769 | 0.0006593 | 1.78508 |
| ('structured', 'Layered 4-ary', 500) | 0.0035562 | 0.0017602 | 2.02034 |
| ('structured', 'Layered 4-ary', 1000) | 0.0105116 | 0.00396229999 | 2.6529 |
| ('structured', 'Layered 4-ary', 2000) | 0.0330917 | 0.00756329999 | 4.3753 |
| ('structured', 'Path', 100) | 2.37999921e-05 | 1.60999916e-05 | 1.47826 |
| ('structured', 'Path', 200) | 4.06000036e-05 | 2.69000011e-05 | 1.50929 |
| ('structured', 'Path', 500) | 9.86000086e-05 | 6.36000041e-05 | 1.55031 |
| ('structured', 'Path', 1000) | 0.000212400002 | 0.000121299992 | 1.75103 |
| ('structured', 'Path', 2000) | 0.000498199995 | 0.000252500002 | 1.97307 |
| ('controlled-mc', 'Binary-rand', 63, 0, 0.25, 'doubling') | 0.000320599996 | 0.000312699995 | 1.02526 |
| ('controlled-mc', 'Binary-rand', 63, 0, 0.25, 'oneshot') | 0.000441299999 | 0.000353800002 | 1.24731 |
| ('controlled-mc', 'Binary-rand', 63, 0, 0.5, 'doubling') | 0.000409499989 | 0.000308799994 | 1.3261 |
| ('controlled-mc', 'Binary-rand', 63, 0, 0.5, 'oneshot') | 0.000486599994 | 0.000347300011 | 1.40109 |
| ('controlled-mc', 'Binary-rand', 63, 0, 0.75, 'doubling') | 0.000777099995 | 0.000619700004 | 1.25399 |
| ('controlled-mc', 'Binary-rand', 63, 0, 0.75, 'oneshot') | 0.000472600004 | 0.000345100008 | 1.36946 |
| ('controlled-mc', 'Binary-rand', 63, 0, 1.0, 'doubling') | 0.0012153 | 0.00091599999 | 1.32675 |
| ('controlled-mc', 'Binary-rand', 63, 0, 1.0, 'oneshot') | 0.000472600004 | 0.000348600006 | 1.35571 |
| ('controlled-mc', 'Binary-rand', 63, 1, 0.25, 'doubling') | 0.000341599996 | 0.000286199996 | 1.19357 |
| ('controlled-mc', 'Binary-rand', 63, 1, 0.25, 'oneshot') | 0.000460099996 | 0.000359600002 | 1.27948 |
| ('controlled-mc', 'Binary-rand', 63, 1, 0.5, 'doubling') | 0.000721699995 | 0.000655100011 | 1.10166 |
| ('controlled-mc', 'Binary-rand', 63, 1, 0.5, 'oneshot') | 0.0004472 | 0.00037139999 | 1.20409 |
| ('controlled-mc', 'Binary-rand', 63, 1, 0.75, 'doubling') | 0.000909399998 | 0.0008198 | 1.10929 |
| ('controlled-mc', 'Binary-rand', 63, 1, 0.75, 'oneshot') | 0.000565799986 | 0.000391500012 | 1.44521 |
| ('controlled-mc', 'Binary-rand', 63, 1, 1.0, 'doubling') | 0.0012237 | 0.00101410001 | 1.20669 |
| ('controlled-mc', 'Binary-rand', 63, 1, 1.0, 'oneshot') | 0.000758900002 | 0.000391900001 | 1.93646 |
| ('controlled-mc', 'Binary-rand', 63, 2, 0.25, 'doubling') | 0.000329400005 | 0.000318899998 | 1.03293 |
| ('controlled-mc', 'Binary-rand', 63, 2, 0.25, 'oneshot') | 0.00041220001 | 0.000364699998 | 1.13024 |
| ('controlled-mc', 'Binary-rand', 63, 2, 0.5, 'doubling') | 0.000813999999 | 0.000661400001 | 1.23072 |
| ('controlled-mc', 'Binary-rand', 63, 2, 0.5, 'oneshot') | 0.000722199999 | 0.000375999996 | 1.92074 |
| ('controlled-mc', 'Binary-rand', 63, 2, 0.75, 'doubling') | 0.000703600002 | 0.0006574 | 1.07028 |
| ('controlled-mc', 'Binary-rand', 63, 2, 0.75, 'oneshot') | 0.000459099989 | 0.000378900004 | 1.21167 |
| ('controlled-mc', 'Binary-rand', 63, 2, 1.0, 'doubling') | 0.000972900001 | 0.00083569999 | 1.16417 |
| ('controlled-mc', 'Binary-rand', 63, 2, 1.0, 'oneshot') | 0.000438400006 | 0.000390000001 | 1.1241 |
| ('controlled-mc', 'Binary-rand', 127, 0, 0.25, 'doubling') | 0.000755199988 | 0.000703900005 | 1.07288 |
| ('controlled-mc', 'Binary-rand', 127, 0, 0.25, 'oneshot') | 0.0010412 | 0.000810900005 | 1.28401 |
| ('controlled-mc', 'Binary-rand', 127, 0, 0.5, 'doubling') | 0.0020851 | 0.0014433 | 1.44468 |
| ('controlled-mc', 'Binary-rand', 127, 0, 0.5, 'oneshot') | 0.000989399996 | 0.000850500001 | 1.16332 |
| ('controlled-mc', 'Binary-rand', 127, 0, 0.75, 'doubling') | 0.00214509999 | 0.00188720001 | 1.13666 |
| ('controlled-mc', 'Binary-rand', 127, 0, 0.75, 'oneshot') | 0.0010857 | 0.000901300009 | 1.20459 |
| ('controlled-mc', 'Binary-rand', 127, 0, 1.0, 'doubling') | 0.00247969999 | 0.00229800001 | 1.07907 |
| ('controlled-mc', 'Binary-rand', 127, 0, 1.0, 'oneshot') | 0.0010318 | 0.000876000006 | 1.17785 |
| ('controlled-mc', 'Binary-rand', 127, 1, 0.25, 'doubling') | 0.00117419999 | 0.000660300007 | 1.77828 |
| ('controlled-mc', 'Binary-rand', 127, 1, 0.25, 'oneshot') | 0.00105950001 | 0.000788599995 | 1.34352 |
| ('controlled-mc', 'Binary-rand', 127, 1, 0.5, 'doubling') | 0.0010966 | 0.0010451 | 1.04928 |
| ('controlled-mc', 'Binary-rand', 127, 1, 0.5, 'oneshot') | 0.000960199992 | 0.000899499995 | 1.06748 |
| ('controlled-mc', 'Binary-rand', 127, 1, 0.75, 'doubling') | 0.0020751 | 0.0021209 | 0.978405 |
| ('controlled-mc', 'Binary-rand', 127, 1, 0.75, 'oneshot') | 0.00103840001 | 0.000944400002 | 1.09953 |
| ('controlled-mc', 'Binary-rand', 127, 1, 1.0, 'doubling') | 0.0020452 | 0.0019288 | 1.06035 |
| ('controlled-mc', 'Binary-rand', 127, 1, 1.0, 'oneshot') | 0.0010147 | 0.000900500003 | 1.12682 |
| ('controlled-mc', 'Binary-rand', 127, 2, 0.25, 'doubling') | 0.0012447 | 0.000729699997 | 1.70577 |
| ('controlled-mc', 'Binary-rand', 127, 2, 0.25, 'oneshot') | 0.0018936 | 0.000838299995 | 2.25886 |
| ('controlled-mc', 'Binary-rand', 127, 2, 0.5, 'doubling') | 0.002148 | 0.0010381 | 2.06916 |
| ('controlled-mc', 'Binary-rand', 127, 2, 0.5, 'oneshot') | 0.0010872 | 0.000820800007 | 1.32456 |
| ('controlled-mc', 'Binary-rand', 127, 2, 0.75, 'doubling') | 0.0015915 | 0.0014372 | 1.10736 |
| ('controlled-mc', 'Binary-rand', 127, 2, 0.75, 'oneshot') | 0.00130829999 | 0.000872299992 | 1.49983 |
| ('controlled-mc', 'Binary-rand', 127, 2, 1.0, 'doubling') | 0.0023716 | 0.00178960001 | 1.32521 |
| ('controlled-mc', 'Binary-rand', 127, 2, 1.0, 'oneshot') | 0.0011425 | 0.000853800011 | 1.33814 |
| ('controlled-mc', 'Binary-rand', 255, 0, 0.25, 'doubling') | 0.0020789 | 0.0014313 | 1.45246 |
| ('controlled-mc', 'Binary-rand', 255, 0, 0.25, 'oneshot') | 0.002589 | 0.001707 | 1.5167 |
| ('controlled-mc', 'Binary-rand', 255, 0, 0.5, 'doubling') | 0.0036708 | 0.002866 | 1.28081 |
| ('controlled-mc', 'Binary-rand', 255, 0, 0.5, 'oneshot') | 0.0024286 | 0.0017827 | 1.36232 |
| ('controlled-mc', 'Binary-rand', 255, 0, 0.75, 'doubling') | 0.0056259 | 0.00368740001 | 1.52571 |
| ('controlled-mc', 'Binary-rand', 255, 0, 0.75, 'oneshot') | 0.00428060001 | 0.0018647 | 2.2956 |
| ('controlled-mc', 'Binary-rand', 255, 0, 1.0, 'doubling') | 0.0080566 | 0.0045656 | 1.76463 |
| ('controlled-mc', 'Binary-rand', 255, 0, 1.0, 'oneshot') | 0.00288879999 | 0.00165349999 | 1.74708 |
| ('controlled-mc', 'Binary-rand', 255, 1, 0.25, 'doubling') | 0.00315969999 | 0.00291780001 | 1.0829 |
| ('controlled-mc', 'Binary-rand', 255, 1, 0.25, 'oneshot') | 0.00478620001 | 0.00185660001 | 2.57794 |
| ('controlled-mc', 'Binary-rand', 255, 1, 0.5, 'doubling') | 0.00529859999 | 0.0039787 | 1.33174 |
| ('controlled-mc', 'Binary-rand', 255, 1, 0.5, 'oneshot') | 0.0026543 | 0.0019739 | 1.3447 |
| ('controlled-mc', 'Binary-rand', 255, 1, 0.75, 'doubling') | 0.0088125 | 0.00492919999 | 1.78782 |
| ('controlled-mc', 'Binary-rand', 255, 1, 0.75, 'oneshot') | 0.00255779999 | 0.00184659999 | 1.38514 |
| ('controlled-mc', 'Binary-rand', 255, 1, 1.0, 'doubling') | 0.0066187 | 0.005523 | 1.19839 |
| ('controlled-mc', 'Binary-rand', 255, 1, 1.0, 'oneshot') | 0.0037996 | 0.001773 | 2.14303 |
| ('controlled-mc', 'Binary-rand', 255, 2, 0.25, 'doubling') | 0.00137510001 | 0.00141870001 | 0.969268 |
| ('controlled-mc', 'Binary-rand', 255, 2, 0.25, 'oneshot') | 0.00208820001 | 0.0017983 | 1.16121 |
| ('controlled-mc', 'Binary-rand', 255, 2, 0.5, 'doubling') | 0.00205559999 | 0.00224720001 | 0.914738 |
| ('controlled-mc', 'Binary-rand', 255, 2, 0.5, 'oneshot') | 0.0027869 | 0.00180529999 | 1.54373 |
| ('controlled-mc', 'Binary-rand', 255, 2, 0.75, 'doubling') | 0.007838 | 0.00384 | 2.04115 |
| ('controlled-mc', 'Binary-rand', 255, 2, 0.75, 'oneshot') | 0.0039993 | 0.00179929999 | 2.2227 |
| ('controlled-mc', 'Binary-rand', 255, 2, 1.0, 'doubling') | 0.00872540001 | 0.0043692 | 1.99702 |
| ('controlled-mc', 'Binary-rand', 255, 2, 1.0, 'oneshot') | 0.0045967 | 0.00178790001 | 2.57101 |
| ('controlled-mc', 'Binary-rand', 511, 0, 0.25, 'doubling') | 0.00449419999 | 0.00256569999 | 1.75165 |
| ('controlled-mc', 'Binary-rand', 511, 0, 0.25, 'oneshot') | 0.00609699999 | 0.0034586 | 1.76285 |
| ('controlled-mc', 'Binary-rand', 511, 0, 0.5, 'doubling') | 0.010348 | 0.0057214 | 1.80865 |
| ('controlled-mc', 'Binary-rand', 511, 0, 0.5, 'oneshot') | 0.0094583 | 0.00356279999 | 2.65474 |
| ('controlled-mc', 'Binary-rand', 511, 0, 0.75, 'doubling') | 0.0104527 | 0.00891050001 | 1.17308 |
| ('controlled-mc', 'Binary-rand', 511, 0, 0.75, 'oneshot') | 0.006438 | 0.0035761 | 1.80029 |
| ('controlled-mc', 'Binary-rand', 511, 0, 1.0, 'doubling') | 0.0145328 | 0.0109702 | 1.32475 |
| ('controlled-mc', 'Binary-rand', 511, 0, 1.0, 'oneshot') | 0.00815400001 | 0.00390760001 | 2.0867 |
| ('controlled-mc', 'Binary-rand', 511, 1, 0.25, 'doubling') | 0.0064848 | 0.0041663 | 1.55649 |
| ('controlled-mc', 'Binary-rand', 511, 1, 0.25, 'oneshot') | 0.0063851 | 0.0036521 | 1.74834 |
| ('controlled-mc', 'Binary-rand', 511, 1, 0.5, 'doubling') | 0.0098305 | 0.0077454 | 1.2692 |
| ('controlled-mc', 'Binary-rand', 511, 1, 0.5, 'oneshot') | 0.00622109999 | 0.00396820001 | 1.56774 |
| ('controlled-mc', 'Binary-rand', 511, 1, 0.75, 'doubling') | 0.0154829 | 0.009737 | 1.59011 |
| ('controlled-mc', 'Binary-rand', 511, 1, 0.75, 'oneshot') | 0.007851 | 0.0039748 | 1.97519 |
| ('controlled-mc', 'Binary-rand', 511, 1, 1.0, 'doubling') | 0.0142658 | 0.0117678 | 1.21227 |
| ('controlled-mc', 'Binary-rand', 511, 1, 1.0, 'oneshot') | 0.0062288 | 0.0037704 | 1.65203 |
| ('controlled-mc', 'Binary-rand', 511, 2, 0.25, 'doubling') | 0.0061899 | 0.00565270001 | 1.09503 |
| ('controlled-mc', 'Binary-rand', 511, 2, 0.25, 'oneshot') | 0.0064425 | 0.0035302 | 1.82497 |
| ('controlled-mc', 'Binary-rand', 511, 2, 0.5, 'doubling') | 0.0104935 | 0.0077817 | 1.34848 |
| ('controlled-mc', 'Binary-rand', 511, 2, 0.5, 'oneshot') | 0.0111103 | 0.0039006 | 2.84836 |
| ('controlled-mc', 'Binary-rand', 511, 2, 0.75, 'doubling') | 0.0108144 | 0.0095993 | 1.12658 |
| ('controlled-mc', 'Binary-rand', 511, 2, 0.75, 'oneshot') | 0.0069003 | 0.00414559999 | 1.66449 |
| ('controlled-mc', 'Binary-rand', 511, 2, 1.0, 'doubling') | 0.0182995 | 0.0110371 | 1.658 |
| ('controlled-mc', 'Binary-rand', 511, 2, 1.0, 'oneshot') | 0.00697320001 | 0.00402590001 | 1.73208 |
| ('controlled-mc', 'Binary-rand', 1023, 0, 0.25, 'doubling') | 0.0104526 | 0.00539770001 | 1.93649 |
| ('controlled-mc', 'Binary-rand', 1023, 0, 0.25, 'oneshot') | 0.0174928 | 0.0071779 | 2.43704 |
| ('controlled-mc', 'Binary-rand', 1023, 0, 0.5, 'doubling') | 0.013662 | 0.0112647 | 1.21282 |
| ('controlled-mc', 'Binary-rand', 1023, 0, 0.5, 'oneshot') | 0.0182893 | 0.00784980001 | 2.32991 |
| ('controlled-mc', 'Binary-rand', 1023, 0, 0.75, 'doubling') | 0.0169688 | 0.0146475 | 1.15848 |
| ('controlled-mc', 'Binary-rand', 1023, 0, 0.75, 'oneshot') | 0.022355 | 0.0075449 | 2.96293 |
| ('controlled-mc', 'Binary-rand', 1023, 0, 1.0, 'doubling') | 0.0285959 | 0.0202937 | 1.4091 |
| ('controlled-mc', 'Binary-rand', 1023, 0, 1.0, 'oneshot') | 0.0192373 | 0.00841900001 | 2.28499 |
| ('controlled-mc', 'Binary-rand', 1023, 1, 0.25, 'doubling') | 0.0104558 | 0.00902519999 | 1.15851 |
| ('controlled-mc', 'Binary-rand', 1023, 1, 0.25, 'oneshot') | 0.0182127 | 0.00761650001 | 2.39122 |
| ('controlled-mc', 'Binary-rand', 1023, 1, 0.5, 'doubling') | 0.0170075 | 0.0154348 | 1.10189 |
| ('controlled-mc', 'Binary-rand', 1023, 1, 0.5, 'oneshot') | 0.0174928 | 0.0082731 | 2.11442 |
| ('controlled-mc', 'Binary-rand', 1023, 1, 0.75, 'doubling') | 0.0255593 | 0.020688 | 1.23547 |
| ('controlled-mc', 'Binary-rand', 1023, 1, 0.75, 'oneshot') | 0.0211703 | 0.0079408 | 2.66602 |
| ('controlled-mc', 'Binary-rand', 1023, 1, 1.0, 'doubling') | 0.032487 | 0.0234064 | 1.38795 |
| ('controlled-mc', 'Binary-rand', 1023, 1, 1.0, 'oneshot') | 0.0194605 | 0.0078549 | 2.4775 |
| ('controlled-mc', 'Binary-rand', 1023, 2, 0.25, 'doubling') | 0.0150055 | 0.0114558 | 1.30986 |
| ('controlled-mc', 'Binary-rand', 1023, 2, 0.25, 'oneshot') | 0.019873 | 0.00751349999 | 2.64497 |
| ('controlled-mc', 'Binary-rand', 1023, 2, 0.5, 'doubling') | 0.0245523 | 0.0156733 | 1.5665 |
| ('controlled-mc', 'Binary-rand', 1023, 2, 0.5, 'oneshot') | 0.0202808 | 0.00795100001 | 2.55072 |
| ('controlled-mc', 'Binary-rand', 1023, 2, 0.75, 'doubling') | 0.0238682 | 0.019195 | 1.24346 |
| ('controlled-mc', 'Binary-rand', 1023, 2, 0.75, 'oneshot') | 0.0216317 | 0.0077939 | 2.77547 |
| ('controlled-mc', 'Binary-rand', 1023, 2, 1.0, 'doubling') | 0.0494967 | 0.0274872 | 1.80072 |
| ('controlled-mc', 'Binary-rand', 1023, 2, 1.0, 'oneshot') | 0.026101 | 0.00850330001 | 3.06951 |
| ('controlled-mc', 'Binary-rand', 2047, 0, 0.25, 'doubling') | 0.0273877 | 0.0180399 | 1.51817 |
| ('controlled-mc', 'Binary-rand', 2047, 0, 0.25, 'oneshot') | 0.0770856 | 0.0158325 | 4.86882 |
| ('controlled-mc', 'Binary-rand', 2047, 0, 0.5, 'doubling') | 0.0373854 | 0.0317182 | 1.17867 |
| ('controlled-mc', 'Binary-rand', 2047, 0, 0.5, 'oneshot') | 0.0799693 | 0.016279 | 4.91242 |
| ('controlled-mc', 'Binary-rand', 2047, 0, 0.75, 'doubling') | 0.0586339 | 0.0409714 | 1.43109 |
| ('controlled-mc', 'Binary-rand', 2047, 0, 0.75, 'oneshot') | 0.0672273 | 0.0165278 | 4.06753 |
| ('controlled-mc', 'Binary-rand', 2047, 0, 1.0, 'doubling') | 0.0569633 | 0.046889 | 1.21485 |
| ('controlled-mc', 'Binary-rand', 2047, 0, 1.0, 'oneshot') | 0.0743541 | 0.0177097 | 4.1985 |
| ('controlled-mc', 'Binary-rand', 2047, 1, 0.25, 'doubling') | 0.0279822 | 0.0175886 | 1.59093 |
| ('controlled-mc', 'Binary-rand', 2047, 1, 0.25, 'oneshot') | 0.0656905 | 0.0165301 | 3.97399 |
| ('controlled-mc', 'Binary-rand', 2047, 1, 0.5, 'doubling') | 0.0405227 | 0.0329448 | 1.23002 |
| ('controlled-mc', 'Binary-rand', 2047, 1, 0.5, 'oneshot') | 0.0726584 | 0.0166279 | 4.36967 |
| ('controlled-mc', 'Binary-rand', 2047, 1, 0.75, 'doubling') | 0.0504056 | 0.0406116 | 1.24116 |
| ('controlled-mc', 'Binary-rand', 2047, 1, 0.75, 'oneshot') | 0.0672771 | 0.0171777 | 3.91654 |
| ('controlled-mc', 'Binary-rand', 2047, 1, 1.0, 'doubling') | 0.06482 | 0.047199 | 1.37333 |
| ('controlled-mc', 'Binary-rand', 2047, 1, 1.0, 'oneshot') | 0.0692714 | 0.0171225 | 4.04564 |
| ('controlled-mc', 'Binary-rand', 2047, 2, 0.25, 'doubling') | 0.020869 | 0.0182419 | 1.14401 |
| ('controlled-mc', 'Binary-rand', 2047, 2, 0.25, 'oneshot') | 0.0647042 | 0.0162574 | 3.97998 |
| ('controlled-mc', 'Binary-rand', 2047, 2, 0.5, 'doubling') | 0.0406072 | 0.030341 | 1.33836 |
| ('controlled-mc', 'Binary-rand', 2047, 2, 0.5, 'oneshot') | 0.0647058 | 0.0160808 | 4.02379 |
| ('controlled-mc', 'Binary-rand', 2047, 2, 0.75, 'doubling') | 0.0463537 | 0.039816 | 1.1642 |
| ('controlled-mc', 'Binary-rand', 2047, 2, 0.75, 'oneshot') | 0.07008 | 0.0172422 | 4.06445 |
| ('controlled-mc', 'Binary-rand', 2047, 2, 1.0, 'doubling') | 0.0829085 | 0.0545715 | 1.51926 |
| ('controlled-mc', 'Binary-rand', 2047, 2, 1.0, 'oneshot') | 0.0774793 | 0.0165503 | 4.68144 |
| ('controlled-mc', 'Binary-unit', 63, 0, 0.25, 'doubling') | 0.000698200005 | 0.000664600011 | 1.05056 |
| ('controlled-mc', 'Binary-unit', 63, 0, 0.25, 'oneshot') | 0.000415700008 | 0.000382300001 | 1.08737 |
| ('controlled-mc', 'Binary-unit', 63, 0, 0.5, 'doubling') | 0.000908500006 | 0.000858799991 | 1.05787 |
| ('controlled-mc', 'Binary-unit', 63, 0, 0.5, 'oneshot') | 0.000432300003 | 0.000397000011 | 1.08892 |
| ('controlled-mc', 'Binary-unit', 63, 0, 0.75, 'doubling') | 0.0011967 | 0.00105210001 | 1.13744 |
| ('controlled-mc', 'Binary-unit', 63, 0, 0.75, 'oneshot') | 0.0004835 | 0.000409800006 | 1.17984 |
| ('controlled-mc', 'Binary-unit', 63, 0, 1.0, 'doubling') | 0.0014048 | 0.00124909999 | 1.12465 |
| ('controlled-mc', 'Binary-unit', 63, 0, 1.0, 'oneshot') | 0.000467900012 | 0.000415100003 | 1.1272 |
| ('controlled-mc', 'Binary-unit', 127, 0, 0.25, 'doubling') | 0.0014906 | 0.00145939999 | 1.02138 |
| ('controlled-mc', 'Binary-unit', 127, 0, 0.25, 'oneshot') | 0.000979200006 | 0.000850800003 | 1.15092 |
| ('controlled-mc', 'Binary-unit', 127, 0, 0.5, 'doubling') | 0.0024446 | 0.0018571 | 1.31635 |
| ('controlled-mc', 'Binary-unit', 127, 0, 0.5, 'oneshot') | 0.0011177 | 0.000822800008 | 1.35841 |
| ('controlled-mc', 'Binary-unit', 127, 0, 0.75, 'doubling') | 0.0038991 | 0.0024647 | 1.58198 |
| ('controlled-mc', 'Binary-unit', 127, 0, 0.75, 'oneshot') | 0.00117369999 | 0.000815599997 | 1.43906 |
| ('controlled-mc', 'Binary-unit', 127, 0, 1.0, 'doubling') | 0.00508680001 | 0.00287910001 | 1.7668 |
| ('controlled-mc', 'Binary-unit', 127, 0, 1.0, 'oneshot') | 0.0011966 | 0.000935000004 | 1.27979 |
| ('controlled-mc', 'Binary-unit', 255, 0, 0.25, 'doubling') | 0.002934 | 0.00300000001 | 0.978 |
| ('controlled-mc', 'Binary-unit', 255, 0, 0.25, 'oneshot') | 0.00248749999 | 0.00184279999 | 1.34985 |
| ('controlled-mc', 'Binary-unit', 255, 0, 0.5, 'doubling') | 0.0054768 | 0.0046138 | 1.18705 |
| ('controlled-mc', 'Binary-unit', 255, 0, 0.5, 'oneshot') | 0.00275049999 | 0.0018676 | 1.47275 |
| ('controlled-mc', 'Binary-unit', 255, 0, 0.75, 'doubling') | 0.00821280001 | 0.0064686 | 1.26964 |
| ('controlled-mc', 'Binary-unit', 255, 0, 0.75, 'oneshot') | 0.0030732 | 0.00174909999 | 1.75702 |
| ('controlled-mc', 'Binary-unit', 255, 0, 1.0, 'doubling') | 0.010121 | 0.00749459999 | 1.35044 |
| ('controlled-mc', 'Binary-unit', 255, 0, 1.0, 'oneshot') | 0.0033481 | 0.0020027 | 1.67179 |
| ('controlled-mc', 'Binary-unit', 511, 0, 0.25, 'doubling') | 0.00700519999 | 0.00576649999 | 1.21481 |
| ('controlled-mc', 'Binary-unit', 511, 0, 0.25, 'oneshot') | 0.00791609999 | 0.0036641 | 2.16045 |
| ('controlled-mc', 'Binary-unit', 511, 0, 0.5, 'doubling') | 0.0156328 | 0.0092044 | 1.69841 |
| ('controlled-mc', 'Binary-unit', 511, 0, 0.5, 'oneshot') | 0.0070418 | 0.0037801 | 1.86286 |
| ('controlled-mc', 'Binary-unit', 511, 0, 0.75, 'doubling') | 0.0192474 | 0.0122201 | 1.57506 |
| ('controlled-mc', 'Binary-unit', 511, 0, 0.75, 'oneshot') | 0.0135652 | 0.00392290001 | 3.45795 |
| ('controlled-mc', 'Binary-unit', 511, 0, 1.0, 'doubling') | 0.0291056 | 0.0162279 | 1.79355 |
| ('controlled-mc', 'Binary-unit', 511, 0, 1.0, 'oneshot') | 0.0100374 | 0.0038123 | 2.6329 |
| ('controlled-mc', 'Binary-unit', 1023, 0, 0.25, 'doubling') | 0.017698 | 0.0156957 | 1.12757 |
| ('controlled-mc', 'Binary-unit', 1023, 0, 0.25, 'oneshot') | 0.0208622 | 0.00801979999 | 2.60134 |
| ('controlled-mc', 'Binary-unit', 1023, 0, 0.5, 'doubling') | 0.0311492 | 0.0233758 | 1.33254 |
| ('controlled-mc', 'Binary-unit', 1023, 0, 0.5, 'oneshot') | 0.0218433 | 0.0085774 | 2.54661 |
| ('controlled-mc', 'Binary-unit', 1023, 0, 0.75, 'doubling') | 0.0488531 | 0.0315085 | 1.55047 |
| ('controlled-mc', 'Binary-unit', 1023, 0, 0.75, 'oneshot') | 0.0255766 | 0.00897520001 | 2.8497 |
| ('controlled-mc', 'Binary-unit', 1023, 0, 1.0, 'doubling') | 0.1013409 | 0.0389675 | 2.60065 |
| ('controlled-mc', 'Binary-unit', 1023, 0, 1.0, 'oneshot') | 0.0314877 | 0.0091675 | 3.43471 |
| ('controlled-mc', 'Binary-unit', 2047, 0, 0.25, 'doubling') | 0.039407 | 0.0334585 | 1.17779 |
| ('controlled-mc', 'Binary-unit', 2047, 0, 0.25, 'oneshot') | 0.0682772 | 0.0169346 | 4.03182 |
| ('controlled-mc', 'Binary-unit', 2047, 0, 0.5, 'doubling') | 0.0657205 | 0.0487469 | 1.3482 |
| ('controlled-mc', 'Binary-unit', 2047, 0, 0.5, 'oneshot') | 0.0736756 | 0.0182092 | 4.04606 |
| ('controlled-mc', 'Binary-unit', 2047, 0, 0.75, 'doubling') | 0.154795 | 0.0720357 | 2.14887 |
| ('controlled-mc', 'Binary-unit', 2047, 0, 0.75, 'oneshot') | 0.1149005 | 0.0190686 | 6.02564 |
| ('controlled-mc', 'Binary-unit', 2047, 0, 1.0, 'doubling') | 0.2963311 | 0.092675 | 3.19753 |
| ('controlled-mc', 'Binary-unit', 2047, 0, 1.0, 'oneshot') | 0.1301335 | 0.0197921 | 6.57502 |
| ('controlled-mc', 'Random', 63, 0, 0.25, 'doubling') | 0.000231600003 | 0.000252099999 | 0.918683 |
| ('controlled-mc', 'Random', 63, 0, 0.25, 'oneshot') | 0.000325999994 | 0.000329400005 | 0.989678 |
| ('controlled-mc', 'Random', 63, 0, 0.5, 'doubling') | 0.000230399994 | 0.000251699996 | 0.915375 |
| ('controlled-mc', 'Random', 63, 0, 0.5, 'oneshot') | 0.000333300006 | 0.000333199991 | 1.0003 |
| ('controlled-mc', 'Random', 63, 0, 0.75, 'doubling') | 0.000260799992 | 0.000268200005 | 0.972409 |
| ('controlled-mc', 'Random', 63, 0, 0.75, 'oneshot') | 0.000315900004 | 0.000353199997 | 0.894394 |
| ('controlled-mc', 'Random', 63, 0, 1.0, 'doubling') | 0.000219099995 | 0.000246199997 | 0.889927 |
| ('controlled-mc', 'Random', 63, 0, 1.0, 'oneshot') | 0.000314699995 | 0.000330399998 | 0.952482 |
| ('controlled-mc', 'Random', 63, 1, 0.25, 'doubling') | 0.000276899998 | 0.00029109999 | 0.95122 |
| ('controlled-mc', 'Random', 63, 1, 0.25, 'oneshot') | 0.000361099999 | 0.0003631 | 0.994492 |
| ('controlled-mc', 'Random', 63, 1, 0.5, 'doubling') | 0.000274800012 | 0.000274399994 | 1.00146 |
| ('controlled-mc', 'Random', 63, 1, 0.5, 'oneshot') | 0.000360200007 | 0.000361099999 | 0.997508 |
| ('controlled-mc', 'Random', 63, 1, 0.75, 'doubling') | 0.000277599989 | 0.000284300011 | 0.976433 |
| ('controlled-mc', 'Random', 63, 1, 0.75, 'oneshot') | 0.000377799995 | 0.000377899996 | 0.999735 |
| ('controlled-mc', 'Random', 63, 1, 1.0, 'doubling') | 0.000318300008 | 0.000280699998 | 1.13395 |
| ('controlled-mc', 'Random', 63, 1, 1.0, 'oneshot') | 0.000440899996 | 0.000369900008 | 1.19194 |
| ('controlled-mc', 'Random', 63, 2, 0.25, 'doubling') | 0.000346800007 | 0.000409799992 | 0.846267 |
| ('controlled-mc', 'Random', 63, 2, 0.25, 'oneshot') | 0.000419899996 | 0.00045739999 | 0.918015 |
| ('controlled-mc', 'Random', 63, 2, 0.5, 'doubling') | 0.000335900011 | 0.000355799988 | 0.94407 |
| ('controlled-mc', 'Random', 63, 2, 0.5, 'oneshot') | 0.000416800001 | 0.000666599997 | 0.625263 |
| ('controlled-mc', 'Random', 63, 2, 0.75, 'doubling') | 0.000524700008 | 0.00070080001 | 0.748716 |
| ('controlled-mc', 'Random', 63, 2, 0.75, 'oneshot') | 0.000437299997 | 0.000383199993 | 1.14118 |
| ('controlled-mc', 'Random', 63, 2, 1.0, 'doubling') | 0.000971500005 | 0.000443700003 | 2.18954 |
| ('controlled-mc', 'Random', 63, 2, 1.0, 'oneshot') | 0.000792899998 | 0.000378100012 | 2.09706 |
| ('controlled-mc', 'Random', 127, 0, 0.25, 'doubling') | 0.0011719 | 0.000534999999 | 2.19047 |
| ('controlled-mc', 'Random', 127, 0, 0.25, 'oneshot') | 0.00131430001 | 0.000780200004 | 1.68457 |
| ('controlled-mc', 'Random', 127, 0, 0.5, 'doubling') | 0.00101170001 | 0.000911499999 | 1.10993 |
| ('controlled-mc', 'Random', 127, 0, 0.5, 'oneshot') | 0.000895400008 | 0.000827199998 | 1.08245 |
| ('controlled-mc', 'Random', 127, 0, 0.75, 'doubling') | 0.001305 | 0.00127969999 | 1.01977 |
| ('controlled-mc', 'Random', 127, 0, 0.75, 'oneshot') | 0.000891899996 | 0.000868499992 | 1.02694 |
| ('controlled-mc', 'Random', 127, 0, 1.0, 'doubling') | 0.0014205 | 0.001246 | 1.14005 |
| ('controlled-mc', 'Random', 127, 0, 1.0, 'oneshot') | 0.000935399992 | 0.000839600005 | 1.1141 |
| ('controlled-mc', 'Random', 127, 1, 0.25, 'doubling') | 0.000547000003 | 0.000540500012 | 1.01203 |
| ('controlled-mc', 'Random', 127, 1, 0.25, 'oneshot') | 0.000946199987 | 0.000837600004 | 1.12966 |
| ('controlled-mc', 'Random', 127, 1, 0.5, 'doubling') | 0.000573800004 | 0.000529199999 | 1.08428 |
| ('controlled-mc', 'Random', 127, 1, 0.5, 'oneshot') | 0.000943499996 | 0.000811100006 | 1.16324 |
| ('controlled-mc', 'Random', 127, 1, 0.75, 'doubling') | 0.000536499996 | 0.00052419999 | 1.02346 |
| ('controlled-mc', 'Random', 127, 1, 0.75, 'oneshot') | 0.000896600002 | 0.000805899996 | 1.11254 |
| ('controlled-mc', 'Random', 127, 1, 1.0, 'doubling') | 0.000546299998 | 0.000526200005 | 1.0382 |
| ('controlled-mc', 'Random', 127, 1, 1.0, 'oneshot') | 0.000916599995 | 0.000808299999 | 1.13398 |
| ('controlled-mc', 'Random', 127, 2, 0.25, 'doubling') | 0.000530500009 | 0.000520199988 | 1.0198 |
| ('controlled-mc', 'Random', 127, 2, 0.25, 'oneshot') | 0.000862999994 | 0.000757400005 | 1.13942 |
| ('controlled-mc', 'Random', 127, 2, 0.5, 'doubling') | 0.000538599998 | 0.000520900008 | 1.03398 |
| ('controlled-mc', 'Random', 127, 2, 0.5, 'oneshot') | 0.000894799989 | 0.000801500006 | 1.11641 |
| ('controlled-mc', 'Random', 127, 2, 0.75, 'doubling') | 0.000546399999 | 0.000520800008 | 1.04916 |
| ('controlled-mc', 'Random', 127, 2, 0.75, 'oneshot') | 0.000883000001 | 0.000798499997 | 1.10582 |
| ('controlled-mc', 'Random', 127, 2, 1.0, 'doubling') | 0.000860800006 | 0.000823599999 | 1.04517 |
| ('controlled-mc', 'Random', 127, 2, 1.0, 'oneshot') | 0.000900200001 | 0.000838799999 | 1.0732 |
| ('controlled-mc', 'Random', 255, 0, 0.25, 'doubling') | 0.00135599999 | 0.00126840001 | 1.06906 |
| ('controlled-mc', 'Random', 255, 0, 0.25, 'oneshot') | 0.0022279 | 0.0018531 | 1.20226 |
| ('controlled-mc', 'Random', 255, 0, 0.5, 'doubling') | 0.00125869999 | 0.0012921 | 0.974151 |
| ('controlled-mc', 'Random', 255, 0, 0.5, 'oneshot') | 0.0022583 | 0.001882 | 1.19995 |
| ('controlled-mc', 'Random', 255, 0, 0.75, 'doubling') | 0.0012715 | 0.00128730001 | 0.987726 |
| ('controlled-mc', 'Random', 255, 0, 0.75, 'oneshot') | 0.0023139 | 0.0018886 | 1.22519 |
| ('controlled-mc', 'Random', 255, 0, 1.0, 'doubling') | 0.0011576 | 0.00126399999 | 0.915823 |
| ('controlled-mc', 'Random', 255, 0, 1.0, 'oneshot') | 0.0025411 | 0.00185649999 | 1.36876 |
| ('controlled-mc', 'Random', 255, 1, 0.25, 'doubling') | 0.00129300001 | 0.0012557 | 1.0297 |
| ('controlled-mc', 'Random', 255, 1, 0.25, 'oneshot') | 0.0023318 | 0.00196380001 | 1.18739 |
| ('controlled-mc', 'Random', 255, 1, 0.5, 'doubling') | 0.0012825 | 0.0012191 | 1.05201 |
| ('controlled-mc', 'Random', 255, 1, 0.5, 'oneshot') | 0.0023127 | 0.0019011 | 1.21651 |
| ('controlled-mc', 'Random', 255, 1, 0.75, 'doubling') | 0.00116449999 | 0.00113 | 1.03053 |
| ('controlled-mc', 'Random', 255, 1, 0.75, 'oneshot') | 0.0024878 | 0.00181029999 | 1.37425 |
| ('controlled-mc', 'Random', 255, 1, 1.0, 'doubling') | 0.0014166 | 0.00116249999 | 1.21858 |
| ('controlled-mc', 'Random', 255, 1, 1.0, 'oneshot') | 0.00243230001 | 0.00181229999 | 1.34211 |
| ('controlled-mc', 'Random', 255, 2, 0.25, 'doubling') | 0.00121249999 | 0.0011176 | 1.08491 |
| ('controlled-mc', 'Random', 255, 2, 0.25, 'oneshot') | 0.0022473 | 0.0017699 | 1.26973 |
| ('controlled-mc', 'Random', 255, 2, 0.5, 'doubling') | 0.0010871 | 0.00106970001 | 1.01627 |
| ('controlled-mc', 'Random', 255, 2, 0.5, 'oneshot') | 0.0022497 | 0.00171180001 | 1.31423 |
| ('controlled-mc', 'Random', 255, 2, 0.75, 'doubling') | 0.0018666 | 0.00180320001 | 1.03516 |
| ('controlled-mc', 'Random', 255, 2, 0.75, 'oneshot') | 0.00231739999 | 0.00182960001 | 1.26662 |
| ('controlled-mc', 'Random', 255, 2, 1.0, 'doubling') | 0.00187739999 | 0.001821 | 1.03097 |
| ('controlled-mc', 'Random', 255, 2, 1.0, 'oneshot') | 0.0024938 | 0.00179169999 | 1.39186 |
| ('controlled-mc', 'Random', 511, 0, 0.25, 'doubling') | 0.0025852 | 0.00242239999 | 1.06721 |
| ('controlled-mc', 'Random', 511, 0, 0.25, 'oneshot') | 0.0061161 | 0.00374069999 | 1.63501 |
| ('controlled-mc', 'Random', 511, 0, 0.5, 'doubling') | 0.002465 | 0.00258859999 | 0.952252 |
| ('controlled-mc', 'Random', 511, 0, 0.5, 'oneshot') | 0.00649839999 | 0.00421839999 | 1.54049 |
| ('controlled-mc', 'Random', 511, 0, 0.75, 'doubling') | 0.0023198 | 0.00262699999 | 0.883061 |
| ('controlled-mc', 'Random', 511, 0, 0.75, 'oneshot') | 0.00578250001 | 0.0041299 | 1.40015 |
| ('controlled-mc', 'Random', 511, 0, 1.0, 'doubling') | 0.002712 | 0.0025721 | 1.05439 |
| ('controlled-mc', 'Random', 511, 0, 1.0, 'oneshot') | 0.00653669999 | 0.0039487 | 1.65541 |
| ('controlled-mc', 'Random', 511, 1, 0.25, 'doubling') | 0.0027061 | 0.0022797 | 1.18704 |
| ('controlled-mc', 'Random', 511, 1, 0.25, 'oneshot') | 0.0066618 | 0.00445940001 | 1.49388 |
| ('controlled-mc', 'Random', 511, 1, 0.5, 'doubling') | 0.00265530001 | 0.0024253 | 1.09483 |
| ('controlled-mc', 'Random', 511, 1, 0.5, 'oneshot') | 0.0063588 | 0.0040972 | 1.55199 |
| ('controlled-mc', 'Random', 511, 1, 0.75, 'doubling') | 0.00245900001 | 0.0022966 | 1.07071 |
| ('controlled-mc', 'Random', 511, 1, 0.75, 'oneshot') | 0.0064993 | 0.0040376 | 1.60969 |
| ('controlled-mc', 'Random', 511, 1, 1.0, 'doubling') | 0.0058937 | 0.00501050001 | 1.17627 |
| ('controlled-mc', 'Random', 511, 1, 1.0, 'oneshot') | 0.0067675 | 0.004317 | 1.56764 |
| ('controlled-mc', 'Random', 511, 2, 0.25, 'doubling') | 0.0026206 | 0.00238749999 | 1.09763 |
| ('controlled-mc', 'Random', 511, 2, 0.25, 'oneshot') | 0.0060163 | 0.0037762 | 1.59322 |
| ('controlled-mc', 'Random', 511, 2, 0.5, 'doubling') | 0.00264559999 | 0.0023408 | 1.13021 |
| ('controlled-mc', 'Random', 511, 2, 0.5, 'oneshot') | 0.0067552 | 0.00376780001 | 1.79288 |
| ('controlled-mc', 'Random', 511, 2, 0.75, 'doubling') | 0.0024312 | 0.0023451 | 1.03671 |
| ('controlled-mc', 'Random', 511, 2, 0.75, 'oneshot') | 0.0055786 | 0.00391679999 | 1.42427 |
| ('controlled-mc', 'Random', 511, 2, 1.0, 'doubling') | 0.0026223 | 0.00247770001 | 1.05836 |
| ('controlled-mc', 'Random', 511, 2, 1.0, 'oneshot') | 0.00568040001 | 0.00432970001 | 1.31196 |
| ('controlled-mc', 'Random', 1023, 0, 0.25, 'doubling') | 0.0047564 | 0.0048122 | 0.988404 |
| ('controlled-mc', 'Random', 1023, 0, 0.25, 'oneshot') | 0.0178439 | 0.0082081 | 2.17394 |
| ('controlled-mc', 'Random', 1023, 0, 0.5, 'doubling') | 0.00434460001 | 0.0049369 | 0.880026 |
| ('controlled-mc', 'Random', 1023, 0, 0.5, 'oneshot') | 0.0173734 | 0.00837540001 | 2.07434 |
| ('controlled-mc', 'Random', 1023, 0, 0.75, 'doubling') | 0.00809989999 | 0.00734890001 | 1.10219 |
| ('controlled-mc', 'Random', 1023, 0, 0.75, 'oneshot') | 0.019494 | 0.00818969999 | 2.38031 |
| ('controlled-mc', 'Random', 1023, 0, 1.0, 'doubling') | 0.0108103 | 0.0100165 | 1.07925 |
| ('controlled-mc', 'Random', 1023, 0, 1.0, 'oneshot') | 0.0203489 | 0.0081009 | 2.51193 |
| ('controlled-mc', 'Random', 1023, 1, 0.25, 'doubling') | 0.0048595 | 0.00454699999 | 1.06873 |
| ('controlled-mc', 'Random', 1023, 1, 0.25, 'oneshot') | 0.0190446 | 0.0089395 | 2.13039 |
| ('controlled-mc', 'Random', 1023, 1, 0.5, 'doubling') | 0.00484160001 | 0.00509979999 | 0.949371 |
| ('controlled-mc', 'Random', 1023, 1, 0.5, 'oneshot') | 0.0183659 | 0.00904559999 | 2.03037 |
| ('controlled-mc', 'Random', 1023, 1, 0.75, 'doubling') | 0.00816259999 | 0.007833 | 1.04208 |
| ('controlled-mc', 'Random', 1023, 1, 0.75, 'oneshot') | 0.0177957 | 0.00850530001 | 2.09231 |
| ('controlled-mc', 'Random', 1023, 1, 1.0, 'doubling') | 0.0108243 | 0.011127 | 0.972796 |
| ('controlled-mc', 'Random', 1023, 1, 1.0, 'oneshot') | 0.0187567 | 0.0087526 | 2.14299 |
| ('controlled-mc', 'Random', 1023, 2, 0.25, 'doubling') | 0.0052454 | 0.00454159999 | 1.15497 |
| ('controlled-mc', 'Random', 1023, 2, 0.25, 'oneshot') | 0.0174602 | 0.0093687 | 1.86367 |
| ('controlled-mc', 'Random', 1023, 2, 0.5, 'doubling') | 0.0045157 | 0.0049843 | 0.905985 |
| ('controlled-mc', 'Random', 1023, 2, 0.5, 'oneshot') | 0.0182877 | 0.00964280001 | 1.89651 |
| ('controlled-mc', 'Random', 1023, 2, 0.75, 'doubling') | 0.0050913 | 0.00486679999 | 1.04613 |
| ('controlled-mc', 'Random', 1023, 2, 0.75, 'oneshot') | 0.0186881 | 0.00971700001 | 1.92324 |
| ('controlled-mc', 'Random', 1023, 2, 1.0, 'doubling') | 0.0051785 | 0.0048193 | 1.07453 |
| ('controlled-mc', 'Random', 1023, 2, 1.0, 'oneshot') | 0.0184688 | 0.00965579999 | 1.91272 |
| ('controlled-mc', 'Random', 2047, 0, 0.25, 'doubling') | 0.0108411 | 0.009506 | 1.14045 |
| ('controlled-mc', 'Random', 2047, 0, 0.25, 'oneshot') | 0.0676881 | 0.0179414 | 3.77273 |
| ('controlled-mc', 'Random', 2047, 0, 0.5, 'doubling') | 0.0241483 | 0.0159426 | 1.5147 |
| ('controlled-mc', 'Random', 2047, 0, 0.5, 'oneshot') | 0.0751567 | 0.019101 | 3.9347 |
| ('controlled-mc', 'Random', 2047, 0, 0.75, 'doubling') | 0.0185769 | 0.0144415 | 1.28636 |
| ('controlled-mc', 'Random', 2047, 0, 0.75, 'oneshot') | 0.0819891 | 0.0190688 | 4.29965 |
| ('controlled-mc', 'Random', 2047, 0, 1.0, 'doubling') | 0.0257457 | 0.0146094 | 1.76227 |
| ('controlled-mc', 'Random', 2047, 0, 1.0, 'oneshot') | 0.0685612 | 0.0191285 | 3.58424 |
| ('controlled-mc', 'Random', 2047, 1, 0.25, 'doubling') | 0.0103829 | 0.0084888 | 1.22313 |
| ('controlled-mc', 'Random', 2047, 1, 0.25, 'oneshot') | 0.0673158 | 0.0173355 | 3.88312 |
| ('controlled-mc', 'Random', 2047, 1, 0.5, 'doubling') | 0.0101581 | 0.00859429999 | 1.18196 |
| ('controlled-mc', 'Random', 2047, 1, 0.5, 'oneshot') | 0.0840817 | 0.0173936 | 4.83406 |
| ('controlled-mc', 'Random', 2047, 1, 0.75, 'doubling') | 0.0143269 | 0.0086666 | 1.65312 |
| ('controlled-mc', 'Random', 2047, 1, 0.75, 'oneshot') | 0.0666012 | 0.0177701 | 3.74794 |
| ('controlled-mc', 'Random', 2047, 1, 1.0, 'doubling') | 0.00984649999 | 0.008521 | 1.15556 |
| ('controlled-mc', 'Random', 2047, 1, 1.0, 'oneshot') | 0.0654016 | 0.0195821 | 3.33987 |
| ('controlled-mc', 'Random', 2047, 2, 0.25, 'doubling') | 0.0101978 | 0.0103117 | 0.988954 |
| ('controlled-mc', 'Random', 2047, 2, 0.25, 'oneshot') | 0.0616278 | 0.0210254 | 2.93111 |
| ('controlled-mc', 'Random', 2047, 2, 0.5, 'doubling') | 0.0142488 | 0.009985 | 1.42702 |
| ('controlled-mc', 'Random', 2047, 2, 0.5, 'oneshot') | 0.0680003 | 0.0193869 | 3.50754 |
| ('controlled-mc', 'Random', 2047, 2, 0.75, 'doubling') | 0.0261034 | 0.015146 | 1.72345 |
| ('controlled-mc', 'Random', 2047, 2, 0.75, 'oneshot') | 0.0789702 | 0.0205512 | 3.84261 |
| ('controlled-mc', 'Random', 2047, 2, 1.0, 'doubling') | 0.0187745 | 0.0155208 | 1.20963 |
| ('controlled-mc', 'Random', 2047, 2, 1.0, 'oneshot') | 0.0693711 | 0.020466 | 3.38958 |
