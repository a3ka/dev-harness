#!/usr/bin/env bash
# НЕ БАРЬЕР: единый источник размещения рабочего состояния (234).
#
# Постоянная база выбирается ОДИН раз и обоими потребителями (make_task,
# spawn_agent): HARNESS_AGENT_STATE_HOME, иначе
# ${XDG_STATE_HOME:-$HOME/.local/state}/dev-harness-agent-state. Внешний
# MANIFEST и рабочий worktree живут под этой базой; смена переменной окружения
# меняет оба.
#
# TMPDIR остаётся только скратчем: он решает, где лежат одноразовые файлы, а не
# где живёт сохраняемое состояние. Канонизация пути, проверка общего .git и
# всех checkout'ов — в потребителях (свои _state_path_canonical /
# _state_base_is_safe), здесь только ВЫБОР базы.

agent_state_base() {
  printf '%s' "${HARNESS_AGENT_STATE_HOME:-${XDG_STATE_HOME:-$HOME/.local/state}/dev-harness-agent-state}"
}
