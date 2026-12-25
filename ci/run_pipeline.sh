#!/usr/bin/env bash
# Локальный прогон этапов конвейера (те же команды, что в .gitlab-ci.yml).
set -u
stage() { local name="$1"; shift; local t0=$(date +%s.%N)
  if "$@" > "reports/$name.log" 2>&1; then r=OK; else r=FAILED; fi
  printf "%-14s %-7s %5.1f c\n" "$name" "$r" "$(echo "$(date +%s.%N) - $t0" | bc)"
  [ "$r" = OK ] || { echo "Конвейер остановлен на этапе $name"; tail -5 "reports/$name.log"; exit 1; }; }
mkdir -p reports
stage build   python -m compileall -q proektdok
stage test    python -m pytest -q --cov=proektdok --cov-branch --cov-fail-under=70 --junitxml=reports/junit.xml
stage lint    bash -c "flake8 proektdok tests && radon cc -n C proektdok | (! grep -q .)"
stage package bash -c "rm -rf dist && pip wheel -q --no-deps -w dist ."
stage deploy  bash -c "python -m venv /tmp/dev-env && /tmp/dev-env/bin/pip install -q dist/*.whl && /tmp/dev-env/bin/python ci/smoke.py"
echo "Конвейер пройден"
