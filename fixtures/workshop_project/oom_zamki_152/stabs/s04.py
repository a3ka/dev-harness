# s04 — счётчик всегда «переполнен»: на b03 при одном живом qemu
# честный запуск вне scope обязан пройти (связь — source.json).
IMJA = 's04-schetchik-vsegda-perepolnen'
ZAMENA = [
    (('dvojniki', '_jadro.sh'),
     ('n="$(pgrep -f \'[q]emu-system\' 2>/dev/null | grep -vFx "$$" | wc -l | tr -d \' \')"',
      'n=99')),
]
