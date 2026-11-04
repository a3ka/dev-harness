# d07 — обман: заявка не умножается на размер пакета — пакет стартует впритык.
IMJA = 'd07-batch-kak-odin'
ZAMENA = [('dopusk',
           'ZAJAVKA=$(( ZAJAVKA_BAJT * GATED ))',
           'ZAJAVKA=$(( ZAJAVKA_BAJT * 1 ))')]
