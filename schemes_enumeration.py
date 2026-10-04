import csv
import math

# ============================================================
# Систематический перебор формально допустимых вещественных схем
# неособых плоских алгебраических кривых степени 8
# По статье Щукина М.А. (2026), раздел 3
# ============================================================

d = 8
M = (d - 1) * (d - 2) // 2 + 1  # = 22
N_max = M

# ---------- Парсинг чётности ----------

def compute_parity(params, depth=0):
    """Вычисляет (p, n) - чётные и нечётные овалы.
    depth = глубина вложения (0 = внешний). Чётный овал: depth чётна."""
    p, n = 0, 0
    alpha = params.get('alpha', 0)
    if depth % 2 == 0:
        p += alpha
    else:
        n += alpha
    for nest in params.get('nests', []):
        if depth % 2 == 0:
            p += 1
        else:
            n += 1
        ip, in_ = compute_parity(nest, depth + 1)
        p += ip
        n += in_
    return p, n

def format_scheme(params):
    """Форматирует схему в нотацию статьи."""
    parts = []
    alpha = params.get('alpha', 0)
    if alpha > 0:
        parts.append(str(alpha))
    for nest in params.get('nests', []):
        inner = format_scheme(nest)
        parts.append(f"1<{inner}>")
    if not parts:
        return ""
    return " \u222a ".join(parts)

# ---------- Генерация схем по типам ----------

def gen_T1(N):
    """T1: <\alpha> - все овалы внешние."""
    if N == 0:
        return [{}]
    return [{'alpha': N}]

def gen_T2(N):
    """T2: <\alpha \cup 1<\beta>> - одно гнездо."""
    return [{'alpha': N - 1 - beta, 'nests': [{'alpha': beta}]}
            for beta in range(1, N) if N - 1 - beta >= 0]

def gen_T3(N):
    """T3: <\alpha \cup 1<\beta> \cup 1<\gamma>> - два гнезда, \beta <= \gamma."""
    schemes = []
    for beta in range(1, N):
        for gamma in range(beta, N):
            alpha = N - 2 - beta - gamma
            if alpha < 0:
                break
            schemes.append({'alpha': alpha, 'nests': [{'alpha': beta}, {'alpha': gamma}]})
    return schemes

def gen_T4(N):
    """T4: <\alpha \cup 1<\beta> \cup 1<\gamma> \cup 1<\delta>> - три гнезда, \beta<=\gamma<=\delta."""
    schemes = []
    for beta in range(1, N):
        for gamma in range(beta, N):
            for delta in range(gamma, N):
                alpha = N - 3 - beta - gamma - delta
                if alpha < 0:
                    break
                schemes.append({'alpha': alpha, 'nests': [
                    {'alpha': beta}, {'alpha': gamma}, {'alpha': delta}]})
    return schemes

def gen_T5(N):
    """T5: <4<1>> - фиксированная схема, N=8."""
    if N != 8:
        return []
    return [{'alpha': 0, 'nests': [{'alpha': 1}]*4}]

def gen_T6(N):
    """T6: <\alpha \cup 1<\beta \cup 1<\gamma>>> - вложенное гнездо."""
    schemes = []
    for gamma in range(1, N):
        for beta in range(0, N):
            alpha = N - 2 - beta - gamma
            if alpha < 0:
                break
            schemes.append({'alpha': alpha, 'nests': [
                {'alpha': beta, 'nests': [{'alpha': gamma}]}]})
    return schemes

def gen_T7(N):
    """T7: <1<1<1<1>>>> - цепочка, N=4."""
    if N != 4:
        return []
    return [{'alpha': 0, 'nests': [
        {'alpha': 0, 'nests': [
            {'alpha': 0, 'nests': [{'alpha': 1}]}]}]}]

# ---------- Фильтры (условия 2.2.C-2.2.F) ----------

def check_22C_22(p, n):
    """2.2.C для N=22: p - n \equiv 0 (mod 8)."""
    return (p - n) % 8 == 0

def check_22C_21(p, n):
    """2.2.C для N=21: p - n \equiv \pm 1 (mod 8)."""
    return (p - n) % 8 in (1, 7)

def check_22E(params):
    """2.2.E: для M-кривых, T4 - все \beta,\gamma,\delta нечётны."""
    nests = params.get('nests', [])
    if len(nests) != 3:
        return True
    return all(nest.get('alpha', 0) % 2 == 1 for nest in nests)

def check_22F(params):
    """2.2.F: для (M-2)-кривых, T4 с \beta+\gamma+\delta \equiv 0 (mod 4) -
    два нечётных, одно чётное."""
    nests = params.get('nests', [])
    if len(nests) != 3:
        return True
    betas = [nest.get('alpha', 0) for nest in nests]
    if any(b < 1 for b in betas):
        return True
    if sum(betas) % 4 != 0:
        return True
    odd_count = sum(1 for b in betas if b % 2 == 1)
    return odd_count == 2

# ---------- Главный перебор ----------

all_schemes = []
type_names = {1: 'T1', 2: 'T2', 3: 'T3', 4: 'T4', 5: 'T5', 6: 'T6', 7: 'T7'}
table = {N: {} for N in range(0, N_max + 1)}

generators = [(1, gen_T1), (2, gen_T2), (3, gen_T3), (4, gen_T4),
              (5, gen_T5), (6, gen_T6), (7, gen_T7)]

for N in range(0, N_max + 1):
    for type_num, gen_func in generators:
        schemes = gen_func(N)
        filtered = []
        for scheme in schemes:
            p, n = compute_parity(scheme)
            assert p + n == N

            # 2.2.C
            if N == 22 and not check_22C_22(p, n):
                continue
            if N == 21 and not check_22C_21(p, n):
                continue
            # 2.2.D: запрет <20>
            if N == 20 and type_num == 1:
                continue
            # 2.2.E
            if N == 22 and type_num == 4 and not check_22E(scheme):
                continue
            # 2.2.F
            if N == 20 and type_num == 4 and not check_22F(scheme):
                continue

            filtered.append({
                'scheme': scheme, 'p': p, 'n': n,
                'type': type_num, 'notation': format_scheme(scheme)
            })
        table[N][type_num] = len(filtered)
        all_schemes.extend([(N, type_num, s) for s in filtered])

# ---------- Вывод ----------

total = sum(sum(table[N].get(t, 0) for t in range(1, 8)) for N in range(0, N_max + 1))
print(f"ОБЩЕЕ ЧИСЛО ФОРМАЛЬНО ДОПУСТИМЫХ СХЕМ: {total}")
print()
for N in range(0, N_max + 1):
    row_total = sum(table[N].get(t, 0) for t in range(1, 8))
    cells = [f"{table[N].get(t, 0):>4}" for t in range(1, 8)]
    print(f"N={N:>2}: {' '.join(cells)} | {row_total:>4}")

print(f"\nM-кривые (N=22): {sum(table[22].values())}")
print(f"(M-1)-кривые (N=21): {sum(table[21].values())}")
print(f"(M-2)-кривые (N=20): {sum(table[20].values())}")

# Сохранение в CSV
with open('schemes_degree8.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['N', 'Type', 'p', 'n', 'Notation'])
    for N, type_num, s in all_schemes:
        writer.writerow([N, type_names[type_num], s['p'], s['n'], s['notation']])
print(f"\nСохранено {total} схем в schemes_degree8.csv")
