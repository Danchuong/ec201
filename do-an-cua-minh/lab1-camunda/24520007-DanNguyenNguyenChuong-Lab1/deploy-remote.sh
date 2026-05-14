#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_NAME="$(basename "$SCRIPT_DIR")"

REMOTE_HOST="${REMOTE_HOST:-ojcloud@100.103.107.56}"
REMOTE_BASE_DIR="${REMOTE_BASE_DIR:-/home/ojcloud/deployments/ec201-lab1}"
REMOTE_DIR="${REMOTE_BASE_DIR}/${PROJECT_NAME}"
REMOTE_ENGINE_URL="${REMOTE_ENGINE_URL:-http://127.0.0.1:18080/engine-rest}"

echo "==> Sync project to ${REMOTE_HOST}:${REMOTE_DIR}"
rsync -az --delete \
  --exclude '.DS_Store' \
  --exclude '.git' \
  --exclude 'docker/.env' \
  --exclude 'src/node_modules' \
  --exclude 'report/media' \
  --exclude 'report/~$*.docx' \
  --exclude '*.zip' \
  "${SCRIPT_DIR}/" "${REMOTE_HOST}:${REMOTE_DIR}/"

echo "==> Restart docker compose on remote host"
ssh "${REMOTE_HOST}" "cd '${REMOTE_DIR}/docker' && docker compose up -d --build"

echo "==> Wait for remote Camunda engine"
ssh "${REMOTE_HOST}" "until curl -fsS '${REMOTE_ENGINE_URL}/engine' >/dev/null; do sleep 3; done"

echo "==> Deploy BPMN and Camunda Forms"
ssh "${REMOTE_HOST}" "\
  curl -fsS '${REMOTE_ENGINE_URL}/deployment/create' \
    -F deployment-name='${PROJECT_NAME}' \
    -F enable-duplicate-filtering=false \
    -F deploy-changed-only=false \
    -F 'long-chau-otc-lab1.bpmn=@${REMOTE_DIR}/bpmn/long-chau-otc-lab1.bpmn;type=text/xml' \
    -F 'order-intake.form=@${REMOTE_DIR}/forms/order-intake.form;type=application/json' \
    -F 'pharmacist-review.form=@${REMOTE_DIR}/forms/pharmacist-review.form;type=application/json' \
    -F 'delivery-confirmation.form=@${REMOTE_DIR}/forms/delivery-confirmation.form;type=application/json'"

echo
echo "==> Remote Camunda ready"
echo "Web apps: http://100.103.107.56:18080/camunda/"
echo "REST API: http://100.103.107.56:18080/engine-rest"
