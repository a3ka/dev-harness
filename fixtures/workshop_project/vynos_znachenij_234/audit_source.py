#!/usr/bin/env python3
"""Pinned audit plus exhaustive line disposition, not a new Markdown parser."""
import hashlib
from pathlib import Path

PATH=Path(__file__).resolve().with_name('audit-station.md')
SHA256='4b9b96b58ef6b5209ebd152ba6d0f943545399f44d8af7f49d9610c52f750147'
# Every nonblank source line has one disposition. Mixed rows name the remainder.
# Values: approved contract points, selected meaning, explicit unselected remainder.
SELECTED={
 9:([1],'EK_MODEL -> models установочного реестра','нет'),
 11:([1,2],'remote экранного гарда; station/project PR repositories табло','architecture defaults и gitw уже имеют профиль/ENV; не утверждённые пункты'),
 12:([2],'машинный glob станции и суффиксы журналов mob табло','lib_session/peak defaults уже операционные ENV; их унификация не утверждена'),
 15:([3],'caps, repo basename и выбор группы замка','нет'),
 18:([4],'постоянная база MANIFEST/worktree make_task и spawn_agent','path-guard scratch остаётся временным, это не сохраняемое state'),
 19:([5],'одно ENV-имя маркера для restart/loop/peak','default пути, ORCH_SESSION_START и fallback следа сейчас не меняются'),
 27:([1],'model, три remote, policy path/blob специального допуска','нет'),
 31:([2],'station/project журналы, PR repositories, признаки потоков и plan в табло','registry/workflowPaths уже читается; механизм сохраняется'),
 34:([4],'постоянное размещение пакета и рабочего worktree','нет'),
 35:([4],'MANIFEST обязателен; утрата пакета остаётся отказом','legacy .omp/context main-flow 095 сохраняется, не новый внешний fallback'),
 36:([4],'явный recovery отсутствующего worktree из существующей ветки','обычный повтор и живой worktree остаются отказом; нужен owner v+1 016'),
 49:([1],'смена модели в реестре без правки gate','нет'),
 50:([1,2,3],'переименование repo/checkout меняет gate, табло и группы через данные','нет'),
 51:([3],'caps через конфигурацию групп','часть таймаутов вне пяти утверждённых пунктов'),
 52:([4],'сохранённый пакет после потери scratch и явный recovery','нет'),
 53:([5],'единое ENV-имя трёх участников','нет'),
}
EXCLUDED={
 1:'Заголовок источника, не требование',
 3:'Объект и нормы источника; не добавляет шестой пункт',
 4:'Метод статического аудита; не свидетельство живой установки',
 6:'Шапка таблицы',7:'Разделитель таблицы',
 8:'Основной генератор/models уже согласован; сохраняется',
 10:'Provider exceptions и API variable names вне пяти утверждённых пунктов',
 13:'Системные каталоги уже операционные override; не новое state агентов',
 14:'Metering, GitHub API, IP и протоколы вне утверждённых пунктов',
 16:'Timeouts/thresholds не утверждены; перенос caps не переносит таймауты',
 17:'tmux имя документировано, не требуется литерально',
 20:'Тест-миры, формат и UI-текст сохраняются, не доменные данные',
 22:'Заголовок доказательств',23:'Граница статического чтения',
 25:'Заголовок свидетельств внешних источников',
 26:'models -> семейства уже генерируются; потребитель пункта 1 в строках 9/27',
 28:'Install/peak уже читают машинные ops.env; живые конфиги не проверены',
 29:'Операционный канал loop уже существует и сохраняется',
 30:'workflowPaths resolver и verdicts уже существуют, сохраняются',
 33:'Заголовок /tmp свидетельств',
 37:'Существующее постоянное ops state, не MANIFEST/worktree агентов',
 38:'Непроверенное исчезновение указателей и tmpfiles policy не добавляются в предмет',
 40:'Заголовок не-нарушений',
 41:'Исторический комментарий токена, не доменное значение',
 42:'Ручные механизмы README вне установки и не проверены',
 43:'Константы формата/протокола сохраняются',
 45:'Заголовок методики поиска',46:'Журнал поисков, не новое обязательство',
 48:'Заголовок последствий; пункты ниже отдельно распределены',
}
REQUIREMENTS={
 1:('screen-', ['.omp/extensions/spawn-guard.ts','config/agent_models.json','harness.project.json']),
 2:('dashboard-', ['ops/server/user/orch-tablo','harness.project.json']),
 3:('groups-', ['scripts/zamok_predmeta.sh','config/subject-groups.json']),
 4:('state-', ['scripts/lib_agent_state.sh','scripts/make_task.sh','scripts/spawn_agent.sh']),
 5:('marker-', ['scripts/orch_restart.sh','ops/server/user/orch-loop','ops/server/root/orch-peak']),
}

def snapshot(data=None):
 data=PATH.read_bytes() if data is None else data
 if hashlib.sha256(data).hexdigest()!=SHA256: raise ValueError('AUDIT_SOURCE_SHA256')
 lines=data.decode('utf-8').splitlines()
 nonblank={i for i,line in enumerate(lines,1) if line.strip()}
 if set(SELECTED)&set(EXCLUDED) or set(SELECTED)|set(EXCLUDED)!=nonblank:
  raise ValueError('AUDIT_LINE_COVERAGE')
 rows=[]
 for i in sorted(nonblank):
  points,scope,residual=SELECTED.get(i,([],None,EXCLUDED.get(i)))
  rows.append({'line':i,'text':lines[i-1],'points':points,'selected':scope,'remainder':residual})
 import probe
 return {'path':str(PATH.relative_to(probe.ROOT)),'sha256':SHA256,'lines':rows,
         'requirements':{str(n):{'consumers':paths,'cells':[c for c in probe.CELLS if c.startswith(prefix)]} for n,(prefix,paths) in REQUIREMENTS.items()}}

def validate(data=None,catalog=None):
 expected=snapshot(data)
 if catalog is not None and catalog!=expected: raise ValueError('AUDIT_MAP_DRIFT')
 return expected

if __name__=='__main__':
 result=validate()
 print('AUDIT_SOURCE',result['sha256'],'LINES',len(result['lines']),'POINTS',len(result['requirements']))
