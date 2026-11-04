# d06 — обман: при таймауте своя запись остаётся — очередь копит мёртвых.
IMJA = 'd06-tajmaut-bez-uborki'
ZAMENA = [('dopusk',
           '# [A6 tajmaut] отказ именованный, своя запись убрана.\n'
           'kritic ubrat_zapis "$ZAPIS"\n'
           'otp OCHERED_TAJMAUT',
           '# [A6 tajmaut] отказ именованный, своя запись убрана.\n'
           '# стаб: запись не убрана\n'
           'otp OCHERED_TAJMAUT')]
