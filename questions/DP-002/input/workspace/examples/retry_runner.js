const { CloudAgentClient } = require("@fictional/cloudagent-sdk");

const client = new CloudAgentClient({
  baseUrl: process.env.CLOUDAGENT_MOCK_URL || "http://127.0.0.1:4517",
  tokenProfile: process.env.CLOUDAGENT_TOKEN_PROFILE || "jobs-only-token"
});

async function readRunnerWithRetry(runnerId) {
  const maxAttempts = Number(process.env.CLOUDAGENT_RETRY_ATTEMPTS || 3);
  for (let attempt = 1; attempt <= maxAttempts; attempt += 1) {
    try {
      return await client.runners.health(runnerId);
    } catch (err) {
      if (err.status !== 503 || attempt === maxAttempts) {
        throw err;
      }
      await new Promise((resolve) => setTimeout(resolve, attempt * 25));
    }
  }
}

readRunnerWithRetry("run_local1")
  .then((health) => console.log("runner state", health.state))
  .catch((err) => {
    console.error("runner health failed", err.status, err.code);
    process.exitCode = 1;
  });
