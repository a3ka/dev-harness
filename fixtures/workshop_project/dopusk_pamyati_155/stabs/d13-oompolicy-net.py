# d13 — обман: OOMPolicy=continue не выставляется — смерть процесса добивает сессию.
IMJA = 'd13-oompolicy-net'
ZAMENA = [('orch',
           '-p "MemoryMax=$MEM_MAX" -p MemorySwapMax=0 -p OOMPolicy=continue',
           '-p "MemoryMax=$MEM_MAX" -p MemorySwapMax=0')]
