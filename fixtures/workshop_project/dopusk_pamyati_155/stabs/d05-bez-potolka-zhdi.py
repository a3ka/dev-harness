# d05 — обман: отсутствующий потолок трактуется как «жди», а не именованный пуск.
IMJA = 'd05-bez-potolka-zhdi'
ZAMENA = [('dopusk',
           "if [ \"$cb\" = 'max' ]; then printf 'BEZ_POTOLKA'; return 0; fi",
           "if [ \"$cb\" = 'max' ]; then printf 'ZHDI'; return 0; fi")]
