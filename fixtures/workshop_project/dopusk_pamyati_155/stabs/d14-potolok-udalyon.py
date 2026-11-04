# d14 — обман: потолки памяти из SCOPE изъяты — допуск теряет источник бюджета.
IMJA = 'd14-potolok-udalyon'
ZAMENA = [('orch',
           '-p "MemoryMax=$MEM_MAX" -p MemorySwapMax=0 -p OOMPolicy=continue',
           '-p OOMPolicy=continue')]
