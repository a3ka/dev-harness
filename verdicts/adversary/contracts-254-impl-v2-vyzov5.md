accept
OBJECT=119ae283c6012a061633725eed397bf24ac32f12
СУД: repo=dev-harness; предмет=254; фаза=реализация v2; роль=adversary; вызов=5 (узкий №5 сверх капа по R-0954); сессия=Adversary254e; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=119ae283c6012a061633725eed397bf24ac32f12; предыдущий=verdicts/adversary/contracts-254-impl-v3.md (FAIL; арбитраж predmet-254-otkaz-kompensacii.md; слово R-0924)

## Граница и результат

R-0954 разрешает только дельту Б1/Б2: права, доставка env, приватный deploy/config. На неизменённом OBJECT в проверенных случаях блокирующего нарушения не найдено. Это не приёмка станции. Исследование не доказывает все возможные режимы/ФС. Политика testFinding=residual: зелёная мутация проверки ниже — остаток architect, не блок честного production.

## Остатки

ОСТАТОК: К-08 — укусил; ловец architect. Полная установка не проверяет отказ verify при порче только режима. Воспроизведение из корня: отдельная копия ops внутри tmp/j, без правки OBJECT. Мутация удаляет только три проверки режима в verify, не копирование и не sha256. Этот код запускает ту же `installation()` батареи, что `--installation`:

```sh
python3 -B - <<'PY'
import os,pathlib,subprocess,tempfile,shutil,sys
r=pathlib.Path.cwd(); sys.path.insert(0,str(r/'fixtures/workshop_project/stend_avto_254')); import probe
with tempfile.TemporaryDirectory(dir=r/'tmp/j') as td:
 p=pathlib.Path(td); shutil.copytree(r/'ops',p/'ops'); f=p/'ops/server/install.sh'; s=f.read_text()
 s=s.replace('  check_mode "$BIN_DST/stend-avto" 755 || rc=1','  :').replace('    check_mode "$STEND_DST/$rel" "$(stend_mode "$src")" || rc=1','    :').replace('    check_mode "$STEND_UNIT_DST/$(basename "$src")" 644 || rc=1','    :'); f.write_text(s)
 print('RESULT',probe.installation(p,p))
 env=os.environ.copy(); env.update(HOME=str(p),OPS_SERVER_BIN_DST=str(p/'bin2'),OPS_SERVER_STEND_DST=str(p/'run2'),OPS_SERVER_STEND_UNIT_DST=str(p/'unit2'))
 for args in ('stend-avto','verify-stend-avto'):
  q=subprocess.run(['bash',str(f),args],env=env,capture_output=True,text=True); print('BEFORE',args,q.returncode,q.stdout.strip(),q.stderr.strip())
 (p/'run2/adapter/stend_adapter.py').chmod(0o777); q=subprocess.run(['bash',str(f),'verify-stend-avto'],env=env,capture_output=True,text=True); print('AFTER chmod 0777',q.returncode,q.stdout.strip(),q.stderr.strip())
PY
```

Сырой существенный вывод (`python3 -B tmp/j/bypass254.py`, rc0; пути случайного каталога опущены только в строке установки):

```text
CELL installed-executables GREEN
CELL installed-deploy-environment GREEN
CELL installed-source-owner-only GREEN
CELL installed-source-other-only GREEN
CELL installed-source-canonical GREEN
INSTALL_FILES 15 CELLS 5 FAILURES 0
RESULT 0
BEFORE stend-avto 0 установлено: …
BEFORE verify-stend-avto 0 сверка stend-avto: 15/15
AFTER chmod 0777 0 сверка stend-avto: 15/15
```

На честном OBJECT режим 0777 того же файла даёт rc1. Источник входа — поддерживаемая ручная порча установленного файла; источник механизма — удалённые существующие вызовы `check_mode`. Батарея портит байты, но не режим при вызове verify. Это не доказательство производственного дефекта.

ОСТАТОК: К-08 (ранее) — укусил, preflight-мутант; команда/вывод предыдущего вердикта `origin/wip/254/adversary-v4:verdicts/adversary/contracts-254-impl-v2-vyzov4.md`; ловец architect. Вне дельты, повтор не проводился.
ОСТАТОК: К-12 — укусил ранее, странные URL deploy; команда/вывод в предыдущем вердикте; ловцы architect и оператор live; вне дельты, повтор не проводился.
ОСТАТОК: К-16 — укусил ранее, двойной отказ promote; команда/вывод в предыдущем вердикте; исключение И3 принято R-0924, ловцы консультант и оператор восстановления; не повторялся.
ОСТАТОК: К-01 — SDACHA.md/verify.py содержат ожидания красных production-дверей до исправления; ловец architect, обновление сдаточного артефакта. Других `НЕ ЗАЩИЩАЕТ` с ловцом adversary в контракте нет. sourceCanon не объявлен.

## Исполнение

`B=bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`; TMPDIR=/tmp/dev-harness-verify/adv254e/t, PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. Дверь setup rc0 до предметных прогонов; последовательные батареи:

```text
B --repo .            rc0 CELLS 47 FAILURES 0
B --installation      rc0 INSTALL_FILES 15 CELLS 5 FAILURES 0
B --model             rc0 CELLS 47 FAILURES 0
B --stabs             rc0 STABS 44 ZHIVYH 0; LIVE_ORACLE_STABS 13 ZHIVYH 0
B --catalog           rc0 CELLS 47 STABS 44
B --sintaksis         rc0 SYNTAX 0
python3 -B fixtures/workshop_project/stend_avto_254/context.py  rc0 MISSING 0 EXTRA 0
bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md  rc0 OK
bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md  rc0
bash scripts/check_threat_model.sh . contracts/254-stend-avto.md  rc0 ЗАЩИЩАЕТ 3 НЕ ЗАЩИЩАЕТ 4
```

Независимые испытания в одноразовой копии: `python3 -B tmp/j/probe254.py` rc0. Источник 0400/0700/0744/0645/0775/4755/1700/2755/6755 при umask 0077 и 0000 установлен с ожидаемым 644/755, спецбиты сняты. 0000/0100/0010/0001 не читаются текущим непривилегированным пользователем: установка rc1, не успех, поэтому результат режима для них не измерен. Пустой файл доставлен, симлинк и пустой каталог не доставлены (`find -type f`). В обоих umask повторная установка сохранила хэши и режимы; отдельный приватный sentinel остался 0600 и неизменным. Изменения 0777/0600/0000 и содержимого при сохранённом режиме для adapter, deploy example и установленного service дали verify rc1; честный verify rc0 15/15. Юнит содержит ровно `Environment="STEND_AVTO_DEPLOY=%h/.config/dev-harness/stend-deploy.json"`; инструкция оператора задаёт 0700/0600. Ручной путь через объявленную STEND_AVTO_DEPLOY разрешён README, поэтому не утверждается запрет других значений этой переменной. Установка не вызывает systemctl по коду и сообщает таймер НЕ включён. Образец содержит placeholder `CHANGE-ME-private-file`, не настоящий секрет.

`python3 -B tmp/j/failure254.py` rc0: после честной установки cp-шим пишет частичный tmp и возвращает 1; установка rc1 `ОТКАЗ: запись …/runtime/adapter/stend_adapter.py`, прежний adapter побайтно неизменен, mode 0755, временных файлов нет. Это одна искусственная ошибка записи, не все аварии ФС.

`python3 -B tmp/j/mutants254.py` rc0; мутанты в отдельной копии ops, индивидуальные B --repo COPY --case CASE:
```text
other-x installed-source-owner-only RC 1 CELL installed-source-owner-only RED INSTALLED_MODE_…/adapter/stend_adapter.py
other-x installed-source-canonical RC 0 CELL installed-source-canonical GREEN
group-x installed-source-owner-only RC 1 CELL installed-source-owner-only RED INSTALLED_MODE_…/adapter/stend_adapter.py
group-x installed-source-canonical RC 0 CELL installed-source-canonical GREEN
any-x installed-source-other-only RC 1 CELL installed-source-other-only RED INSTALLED_MODE_…/config/deploy.json.example
any-x installed-source-canonical RC 0 CELL installed-source-canonical GREEN
no-chmod installed-source-owner-only RC 1 CELL installed-source-owner-only RED INSTALLED_MODE_bin/stend-avto,…
no-chmod installed-source-canonical RC 1 CELL installed-source-canonical RED INSTALLED_MODE_bin/stend-avto,…
no-verify-mode installed-source-canonical RC 0 CELL installed-source-canonical GREEN
no-env installed-deploy-environment RC 1 CELL installed-deploy-environment RED INSTALLED_SEAM_INSTALLED_DEPLOY_ENVIRONMENT,INSTALLED_BUILD_NOT_REACHED
no-env installed-executables RC 0 CELL installed-executables GREEN
```

Для no-chmod сосед тоже красный: дефект затрагивает все файлы при данном umask, не свидетельство адресной нейтрализации. Для no-verify-mode полный обход отдельно выше. Позитивный контроль — честные production и модель 47/47 и честная установка 15/15.

## Карта классов

К-01: остаток — устаревший сдаточный лист; setup и двери выше rc0.
К-02: ссылка — sourceCanon не объявлен; R-0954 ограничивает дельту.
К-03: без изменений с вызова 4 за пределами дельты.
К-04: н/п — зоны вне узкого вызова.
К-05: чисто — перечисленные команды и rc выше.
К-06: без изменений с вызова 4; отказы 1/127 и PATH в этом узком вызове отдельно не атакованы.
К-07: чисто — честная установка и модель rc0.
К-08: остаток — зелёный no-verify-mode, полный воспроизводимый обход выше.
К-09: частично — граничные режимы выше; недоступные для чтения и нестандартный stat не доказывают успех установки.
К-10: чисто — наблюдены байты, режимы, код отказа и эффект, не только маркер.
К-11: чисто — независимый stat/hash и отдельная порча, а не лишь verify.
К-12: остаток — ранее обнаруженные URL, вне дельты.
К-13: частично — синтетический sentinel и образец; реальных секретов нет.
К-14: чисто — честная модель, установка и частичный отказ копирования выше.
К-15: остаток — мутант verify пережил полный installation; остальные мутации и соседи выше.
К-16: остаток — принятый двойной отказ, вне дельты.
К-17: н/п — архитектурный компонент не объявлен.

## НЕ ПРОВЕРЕНО

NOT_RUN: B --live (без окружения предусмотрен rc2 NEEDS_ENV, сам не запускался); реальная станция, systemd enable/start и фактическое раскрытие %h в работающем user manager, Docker/PG/браузер, импорт upstream оператором. Не проверены синтетический не-восьмеричный stat, отсутствие инструмента в PATH и 127/1 на этой дельте, конфигурация из cwd независимо от env, несуществующий deploy при прямом запуске adapter; не заявляется их успешное выполнение. Установку исходников без права чтения не следует считать успешной.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adversary254e` rc0, полный вывод:
```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary254e	119ae283c6012a061633725eed397bf24ac32f12
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary254e	119ae283c6012a061633725eed397bf24ac32f12
```
