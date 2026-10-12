# Formally admissible Schemes of Degree 8

Enumeration of formally admissible real schemes of nonsingular
plane algebraic curves of degree 8.

## Result

**2926** formally admissible schemes, satisfying conditions
2.2.A–2.2.F from Viro (1983).

| Class | Schemes |
|-------|---------|
| Total (N=0..22) | 2926 |
| M-curves (N=22) | 104 |
| (M-1)-curves (N=21) | 243 |
| (M-2)-curves (N=20) | 409 |

### Refined count: 2861

Adding two further obstructions reduces the count:

| Step | Obstruction | Removed | Remaining |
|------|-------------|--------:|----------:|
| 0 | Viro 2.2.A–2.2.F (1983) | — | 2926 |
| 1 | prohibitions from Viro's 1989 survey [2] | 63 | 2863 |
| 2 | Orevkov's classification of M-curves [3] | 2 | **2861** |

## Files

- `schemes_enumeration.py` — enumeration script
- `schemes_degree8.csv` — all 2926 schemes with notation, type, (p,n)
- `schemes_summary.csv` — summary by type and N

## Reference

[1] Viro, O. Ya. Plane real curves of degrees 7 and 8: new prohibitions.
Izv. AN SSSR, 1983, vol. 47, no. 5, pp. 1135–1150.

[2] O. Ya. Viro. Plane real algebraic curves: constructions with controlled topology //
Algebra i Analiz. — 1989. — Vol. 1, No. 5. — P. 1–73. (In Russian)

[3] S. Yu. Orevkov. Classification of flexible M-curves of degree 8 up to isotopy // Geom.
Funct. Anal. — 2002. — Vol. 12, no. 4. — P. 723–755.

## Author

Maxim Shchukin, 2nd-year student, South Ural State University.
## Data
12.10.2026

## License

MIT License

Copyright (c) 2026 Maxim Shchukin

Permission is hereby granted, free of charge, to any person obtaining a copy...
