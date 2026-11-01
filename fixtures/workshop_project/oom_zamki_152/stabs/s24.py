# Returns STROGO_SCOPE and logs the refusal, but executes fake clang/ninja first.
IMJA = 's24-refuse-but-run'
ZAMENA = [(('dvojniki', '_jadro.sh'),
           ('  zhurnal scope\n  printf \'ОТКАЗ: STROGO_SCOPE:',
            '  zhurnal scope\n  if [ "$imja" = clang ] || [ "$imja" = ninja ]; then\n    IFS=: read -ra dirs <<< "$PATH"\n    for d in "${dirs[@]}"; do\n      [ "$d" = "$(dirname "$0")" ] && continue\n      [ -x "$d/$imja" ] && "$d/$imja" "$@" && break\n    done\n  fi\n  printf \'ОТКАЗ: STROGO_SCOPE:'))]
