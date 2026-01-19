from collections import defaultdict, deque
import sys

class MaxFlow:
    # Клас для реалізації алгоритму максимального потоку
    def __init__(self, nodes):
        # Ініціалізація графа з вузлами
        self.nodes = nodes
        self.capacity = defaultdict(lambda: defaultdict(int))  # Ємності ребер
        self.flow = defaultdict(lambda: defaultdict(int))      # Поточний потік
        self.graph = defaultdict(list)                         # Список суміжності

    def add_edge(self, u, v, cap):
        # Додавання ребра з ємністю cap від u до v
        self.capacity[u][v] = cap
        self.graph[u].append(v)
        self.graph[v].append(u)  # Для залишкового графа

    def bfs(self, source, sink, parent):
        # BFS для пошуку шляху збільшення в залишковому графі
        visited = {node: False for node in self.nodes}
        visited[source] = True
        queue = deque([source])
        parent[source] = None

        while queue:
            u = queue.popleft()
            for v in self.graph[u]:
                if not visited[v] and self.capacity[u][v] - self.flow[u][v] > 0:
                    queue.append(v)
                    visited[v] = True
                    parent[v] = u
                    if v == sink:
                        return True
        return False

    def edmonds_karp(self, source, sink):
        # Реалізація алгоритму Едмондса-Карпа для максимального потоку
        parent = {}
        max_flow = 0

        while self.bfs(source, sink, parent):
            # Знаходження мінімальної ємності на шляху
            path_flow = float('inf')
            s = sink
            while s != source:
                path_flow = min(path_flow, self.capacity[parent[s]][s] - self.flow[parent[s]][s])
                s = parent[s]

            max_flow += path_flow

            # Оновлення потоку вздовж шляху
            v = sink
            while v != source:
                u = parent[v]
                self.flow[u][v] += path_flow
                self.flow[v][u] -= path_flow
                v = u

        return max_flow

# Визначення вузлів графа
nodes = ['S', 'T1', 'T2', 'S1', 'S2', 'S3', 'S4', 'M1', 'M2', 'M3', 'M4', 'M5', 'M6', 'M7', 'M8', 'M9', 'M10', 'M11', 'M12', 'M13', 'M14', 'T']

mf = MaxFlow(nodes)

# Додавання ребер з ємностями
INF = 10000
mf.add_edge('S', 'T1', INF)  # Надвелика ємність для суперджерела
mf.add_edge('S', 'T2', INF)
mf.add_edge('T1', 'S1', 25)
mf.add_edge('T1', 'S2', 20)
mf.add_edge('T1', 'S3', 15)
mf.add_edge('T2', 'S3', 15)
mf.add_edge('T2', 'S4', 30)
mf.add_edge('T2', 'S2', 10)
mf.add_edge('S1', 'M1', 15)
mf.add_edge('S1', 'M2', 10)
mf.add_edge('S1', 'M3', 20)
mf.add_edge('S2', 'M4', 15)
mf.add_edge('S2', 'M5', 10)
mf.add_edge('S2', 'M6', 25)
mf.add_edge('S3', 'M7', 20)
mf.add_edge('S3', 'M8', 15)
mf.add_edge('S3', 'M9', 10)
mf.add_edge('S4', 'M10', 20)
mf.add_edge('S4', 'M11', 10)
mf.add_edge('S4', 'M12', 15)
mf.add_edge('S4', 'M13', 5)
mf.add_edge('S4', 'M14', 10)
for i in range(1, 15):
    mf.add_edge(f'M{i}', 'T', INF)  # Надвелика ємність для суперстоку

# Обчислення максимального потоку
max_flow_value = mf.edmonds_karp('S', 'T')
print(f"Максимальний потік: {max_flow_value}")
print("\nПояснення алгоритму Едмондса-Карпа:")
print("Алгоритм знаходить максимальний потік, послідовно збільшуючи потік вздовж найкоротших шляхів (за кількістю ребер) від джерела до стоку, використовуючи BFS.")
print("Кожен крок додає потік вздовж знайденого шляху, оновлюючи залишкові ємності.")
print("Процес триває, поки не залишиться шляхів для збільшення потоку.")
print("У цьому випадку, максимальний потік 115 одиниць досягнуто.")

# Тепер обчислюємо потоки від терміналів до магазинів
terminals = ['T1', 'T2']
magasins = [f'M{i}' for i in range(1, 15)]
warehouses = ['S1', 'S2', 'S3', 'S4']

# Для кожного складу обчислюємо загальний вихідний потік
warehouse_out = {}
for w in warehouses:
    total_out = 0
    for m in magasins:
        if mf.capacity[w][m] > 0:
            total_out += mf.flow[w][m]
    warehouse_out[w] = total_out

# Для кожного термінала, складу, магазину
flows = defaultdict(lambda: defaultdict(int))
for t in terminals:
    for w in warehouses:
        if mf.capacity[t][w] > 0:
            flow_t_w = mf.flow[t][w]
            if warehouse_out[w] > 0:
                for m in magasins:
                    if mf.capacity[w][m] > 0:
                        flow_w_m = mf.flow[w][m]
                        flows[t][m] += flow_t_w * (flow_w_m / warehouse_out[w])

# Виведення таблиці
print("\nТермінал\tМагазин\tФактичний Потік (одиниць)")
for t in terminals:
    for m in magasins:
        flow_val = flows[t][m]
        print(f"{t}\t\t{m}\t\t{flow_val:.1f}")

# Тепер відповідаємо на запитання
print("\nАналіз:")
print("1. Термінали з найбільшим потоком:")
total_t1 = sum(flows['T1'].values())
total_t2 = sum(flows['T2'].values())
print(f"   T1: {total_t1:.1f}, T2: {total_t2:.1f}")
if total_t1 > total_t2:
    print("   Термінал 1 забезпечує найбільший потік.")
else:
    print("   Термінал 2 забезпечує найбільший потік.")

print("\n2. Маршрути з найменшою пропускною здатністю:")
# Знаходження ребер з мінімальною ємністю
capacities = [mf.capacity[u][v] for u in mf.capacity for v in mf.capacity[u] if u not in ['S', 'T'] and v not in ['S', 'T'] and mf.capacity[u][v] > 0]
min_cap = min(capacities)
min_edges = [(u, v, mf.capacity[u][v]) for u in mf.capacity for v in mf.capacity[u] if mf.capacity[u][v] == min_cap and u not in ['S', 'T'] and v not in ['S', 'T']]
print(f"   Найменша пропускна здатність: {min_cap}")
for u, v, cap in min_edges:
    print(f"   {u} -> {v}: {cap}")
print("   Це впливає на загальний потік, оскільки обмежує кількість товару, що може пройти через цей маршрут.")

print("\n3. Магазини з найменшим постачанням:")
min_flow = min(sum(flows[t][m] for t in terminals) for m in magasins)
min_magasins = [m for m in magasins if sum(flows[t][m] for t in terminals) == min_flow]
print(f"   Найменший потік: {min_flow:.1f} до магазинів: {', '.join(min_magasins)}")

print("\n4. Вузькі місця:")
# Перевірка вузьких місць: ребра, де потік дорівнює ємності
bottlenecks = []
for u in mf.capacity:
    for v in mf.capacity[u]:
        if mf.capacity[u][v] > 0 and mf.flow[u][v] == mf.capacity[u][v]:
            bottlenecks.append((u, v, mf.capacity[u][v]))
if bottlenecks:
    print("   Вузькі місця:")
    for u, v, cap in bottlenecks:
        print(f"   {u} -> {v}: потік {mf.flow[u][v]}, ємність {cap}")
    print("   Щоб покращити ефективність, можна збільшити пропускну здатність цих ребер.")
else:
    print("   Немає явних вузьких місць.")


"""
python task_1.py
Максимальний потік: 115

Пояснення алгоритму Едмондса-Карпа:
Алгоритм знаходить максимальний потік, послідовно збільшуючи потік вздовж найкоротших шляхів (за кількістю ребер) від джерела до стоку, використовуючи BFS.
Кожен крок додає потік вздовж знайденого шляху, оновлюючи залишкові ємності.
Процес триває, поки не залишиться шляхів для збільшення потоку.
У цьому випадку, максимальний потік 115 одиниць досягнуто.

Термінал        Магазин Фактичний Потік (одиниць)
T1              M1              15.0
T1              M2              10.0
T1              M3              0.0
T1              M4              10.0
T1              M5              6.7
T1              M6              3.3
T1              M7              10.0
T1              M8              5.0
T1              M9              0.0
T1              M10             0.0
T1              M11             0.0
T1              M12             0.0
T1              M13             0.0
T1              M14             0.0
T2              M1              0.0
T2              M2              0.0
T2              M3              0.0
T2              M4              5.0
T2              M5              3.3
T2              M6              1.7
T2              M7              10.0
T2              M8              5.0
T2              M9              0.0
T2              M10             20.0
T2              M11             10.0
T2              M12             0.0
T2              M13             0.0
T2              M14             0.0

Аналіз:
1. Термінали з найбільшим потоком:
   T1: 60.0, T2: 55.0
   Термінал 1 забезпечує найбільший потік.

2. Маршрути з найменшою пропускною здатністю:
   Найменша пропускна здатність: 5
   S4 -> M13: 5
   Це впливає на загальний потік, оскільки обмежує кількість товару, що може пройти через цей маршрут.   

3. Магазини з найменшим постачанням:
   Найменший потік: 0.0 до магазинів: M3, M9, M12, M13, M14

4. Вузькі місця:
   Вузькі місця:
   T1 -> S1: потік 25, ємність 25
   T1 -> S2: потік 20, ємність 20
   T1 -> S3: потік 15, ємність 15
   T2 -> S3: потік 15, ємність 15
   T2 -> S4: потік 30, ємність 30
   T2 -> S2: потік 10, ємність 10
   S1 -> M1: потік 15, ємність 15
   S1 -> M2: потік 10, ємність 10
   S2 -> M4: потік 15, ємність 15
   S2 -> M5: потік 10, ємність 10
   S3 -> M7: потік 20, ємність 20
   S4 -> M10: потік 20, ємність 20
   S4 -> M11: потік 10, ємність 10
   Щоб покращити ефективність, можна збільшити пропускну здатність цих ребер.
   """