const { Client, logger, Variables } = require("camunda-external-task-client-js");

const DEFAULT_BASE_URL = "http://localhost:18080/engine-rest";

function numberFromEnv(name, fallback) {
  const parsed = Number.parseInt(process.env[name] || "", 10);
  return Number.isFinite(parsed) ? parsed : fallback;
}

function createClient(workerId) {
  return new Client({
    baseUrl: process.env.CAMUNDA_BASE_URL || DEFAULT_BASE_URL,
    workerId,
    lockDuration: numberFromEnv("CAMUNDA_LOCK_DURATION_MS", 10000),
    asyncResponseTimeout: numberFromEnv("CAMUNDA_ASYNC_RESPONSE_TIMEOUT_MS", 10000),
    use: logger
  });
}

function getVariable(task, name, fallback = null) {
  const value = task.variables.get(name);
  if (value === undefined || value === null || value === "") {
    return fallback;
  }
  return value;
}

function toVariables(values) {
  const variables = new Variables();

  Object.entries(values).forEach(([name, value]) => {
    if (value !== undefined) {
      variables.set(name, value);
    }
  });

  return variables;
}

async function completeTask(taskService, task, values) {
  await taskService.complete(task, toVariables(values));
}

async function failTask(taskService, task, topic, error) {
  const message = error instanceof Error ? error.message : String(error);
  const details = error instanceof Error && error.stack ? error.stack : message;

  console.error(`[BOT ${topic}] failed taskId=${task.id}: ${message}`);

  await taskService.handleFailure(task, {
    errorMessage: message,
    errorDetails: details,
    retries: 1,
    retryTimeout: 5000
  });
}

function nowIso() {
  return new Date().toISOString();
}

module.exports = {
  completeTask,
  createClient,
  failTask,
  getVariable,
  nowIso
};
