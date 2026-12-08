def fmt_kv(k, v):
    return k + '=' + v

def fmt_table_row(row):
    return ' | '.join(row.split())

k = input()
v = input()
r = input()
print(fmt_kv(k, v))
print(fmt_table_row(r))